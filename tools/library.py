#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The library's gate and its catalog generator.

    python3 tools/library.py check [PATH ...]   run the gate (all algorithms, or those under PATH)
    python3 tools/library.py check --device     run the device programs, tests included, on a GPU
    python3 tools/library.py catalog            rewrite CATALOG.md from the tree

An algorithm is a directory `algorithms/<topic>/<name>/` holding `README.md`
(the task it answers), `<name>.mi` and `<name>_test.mi`. One that the compiler cannot build or run
correctly yet also holds `BLOCKED.md`, which names the symptom.

The gate runs the same steps on every algorithm: a structure check, then
`miri fmt --check`, `miri check` and `miri test` (with the compiler's verifier
on, and again under the heap guard). A ready algorithm must pass every step. A blocked one must pass the
structure check and fail at least one compiler step; when it passes them all
the compiler has caught up, and the gate fails until `BLOCKED.md` is deleted.

A device program (one that declares `gpu` code) needs a GPU to run its tests.
The gate formats and checks it everywhere, and runs its tests only with
`--device`, which judges the device programs alone; CI does that on a runner
with a GPU, nightly, as the compiler's own GPU tests are run.

The compiler is `--miri PATH`, else `$MIRI`, else `miri` on `PATH`.
Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALGORITHMS = ROOT / "algorithms"
CATALOG = ROOT / "CATALOG.md"

LICENSE_LINE = "// SPDX-License-Identifier: MIT"
NAME = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$")
TEST_ATTRIBUTE = re.compile(r"^@test\b", re.MULTILINE)
MAIN_FUNCTION = re.compile(r"^fn\s+main\s*\(", re.MULTILINE)
RUNTIME_DECLARATION = re.compile(r"^\s*(public\s+|private\s+)?runtime\b", re.MULTILINE)
COST_LINE = re.compile(r"^// (Time|Space): (.+(?:\n// (?!Time:|Space:)\S.*)*)", re.MULTILINE)
STDLIB_IMPORT = re.compile(r"^use (system(?:\.[a-z_0-9]+)+)", re.MULTILINE)
MIN_TESTS = 5
DEVICE_CODE = re.compile(r"^\s*gpu\s+(var|let|fn|forall|frame)\b", re.MULTILINE)
BLOCKED_FILE = "BLOCKED.md"
TASK_FILE = "README.md"
TITLE_SUFFIX = " in Miri"


@dataclass
class Algorithm:
    directory: Path

    @property
    def name(self) -> str:
        return self.directory.name

    @property
    def topic(self) -> str:
        return self.directory.parent.name

    @property
    def label(self) -> str:
        return f"{self.topic}/{self.name}"

    @property
    def solution(self) -> Path:
        return self.directory / f"{self.name}.mi"

    @property
    def tests(self) -> Path:
        return self.directory / f"{self.name}_test.mi"

    @property
    def task(self) -> Path:
        return self.directory / TASK_FILE

    @property
    def footer(self) -> str:
        """The line that closes every task statement: where the code is, and what it is part of."""
        return (
            f"Solution: [`{self.solution.name}`]({self.solution.name}) · "
            f"Tests: [`{self.tests.name}`]({self.tests.name}) · "
            "Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the "
            "[Miri programming language](https://miri-lang.org)."
        )

    @property
    def blocked(self) -> bool:
        return (self.directory / BLOCKED_FILE).exists()

    @property
    def device(self) -> bool:
        """Whether the algorithm declares device code, so its tests need a GPU."""
        return any(
            path.exists() and DEVICE_CODE.search(read(path)) for path in (self.solution, self.tests)
        )


@dataclass
class Step:
    name: str
    passed: bool
    detail: str = ""


@dataclass
class Verdict:
    algorithm: Algorithm
    structure: list[str] = field(default_factory=list)
    steps: list[Step] = field(default_factory=list)
    tests_deferred: bool = False

    @property
    def failed_steps(self) -> list[Step]:
        return [step for step in self.steps if not step.passed]

    @property
    def outcome(self) -> str:
        if self.structure:
            return "invalid"
        if self.algorithm.blocked:
            # A device program may be blocked only by what its kernels do when they
            # run, so without a GPU a clean check does not show it is unblocked.
            return "blocked" if self.failed_steps or self.tests_deferred else "unblocked"
        return "failed" if self.failed_steps else "ready"


def discover(paths: list[str]) -> list[Algorithm]:
    found = sorted(
        (Algorithm(directory) for directory in ALGORITHMS.glob("*/*") if directory.is_dir()),
        key=lambda algorithm: algorithm.label,
    )
    if not paths:
        return found
    wanted = [Path(path).resolve() for path in paths]
    return [
        algorithm
        for algorithm in found
        if any(root == algorithm.directory or root in algorithm.directory.parents for root in wanted)
    ]


def stray_entries() -> list[str]:
    """Everything under `algorithms/` that is not `<topic>/<name>/`."""
    problems = []
    for topic in sorted(ALGORITHMS.iterdir()):
        if topic.name.startswith("."):
            continue
        if not topic.is_dir():
            problems.append(f"algorithms/{topic.name}: only topic directories live here")
            continue
        if not NAME.match(topic.name):
            problems.append(f"algorithms/{topic.name}: a topic is named in snake_case")
        for entry in sorted(topic.iterdir()):
            if not entry.is_dir() and not entry.name.startswith("."):
                problems.append(f"algorithms/{topic.name}/{entry.name}: a topic holds only algorithm directories")
    return problems


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def check_structure(algorithm: Algorithm) -> list[str]:
    problems = []
    if not NAME.match(algorithm.name):
        problems.append("the directory is named in snake_case")
    expected = {TASK_FILE, algorithm.solution.name, algorithm.tests.name}
    present = {entry.name for entry in algorithm.directory.iterdir() if not entry.name.startswith(".")}
    for missing in sorted(expected - present):
        problems.append(f"{missing} is missing")
    for extra in sorted(present - expected - {BLOCKED_FILE}):
        problems.append(f"{extra} does not belong: an algorithm is {TASK_FILE}, its solution and its tests")
    if problems:
        return problems

    task = read(algorithm.task).strip().splitlines()
    if len(task) < 3 or not task[0].startswith("# ") or not task[0].endswith(TITLE_SUFFIX):
        problems.append(f"{TASK_FILE} opens with a `# <Algorithm>{TITLE_SUFFIX}` line and states the task below it")
    elif task[-1] != algorithm.footer or task[-3:-1] != ["---", ""]:
        problems.append(f"{TASK_FILE} closes with a `---` line, a blank line, and this line:\n      {algorithm.footer}")

    solution = read(algorithm.solution)
    tests = read(algorithm.tests)
    for path, source in ((algorithm.solution, solution), (algorithm.tests, tests)):
        if source.splitlines()[:1] != [LICENSE_LINE]:
            problems.append(f"{path.name} opens with `{LICENSE_LINE}`")
        if RUNTIME_DECLARATION.search(source):
            problems.append(f"{path.name} declares a `runtime` function: a program here uses only the language and its standard library")
        if MAIN_FUNCTION.search(source):
            problems.append(f"{path.name} declares `main`: an algorithm is a library, and its tests are its entry points")
    if TITLE_SUFFIX.strip() not in "".join(solution.splitlines()[2:3]):
        problems.append(f"{algorithm.solution.name} names the algorithm and the language in the first line of its header comment (`// <Algorithm>{TITLE_SUFFIX} ...`)")
    if {kind for kind, _ in COST_LINE.findall(solution)} != {"Time", "Space"}:
        problems.append(f"{algorithm.solution.name} states its cost in the header comment, on `// Time:` and `// Space:` lines")
    if TEST_ATTRIBUTE.search(solution):
        problems.append(f"{algorithm.solution.name} holds a `@test`: tests live in {algorithm.tests.name}")
    if f"use local.{algorithm.name}" not in tests:
        problems.append(f"{algorithm.tests.name} imports the solution with `use local.{algorithm.name}`")
    count = len(TEST_ATTRIBUTE.findall(tests))
    if count < MIN_TESTS:
        problems.append(f"{algorithm.tests.name} holds {count} tests; the floor is {MIN_TESTS}")
    if algorithm.blocked:
        note = read(algorithm.directory / BLOCKED_FILE)
        if not note.startswith("# ") or "```miri" not in note:
            problems.append(f"{BLOCKED_FILE} opens with a `# ` line naming the symptom and carries a minimal ```miri repro")
    return problems


class Compiler:
    def __init__(self, binary: str, timeout: float):
        self.binary = binary
        self.timeout = timeout

    def run(self, arguments: list[str], cwd: Path, extra_env: dict[str, str] | None = None) -> tuple[int | None, str]:
        """Runs the compiler; returns its exit status (None on a timeout) and its output."""
        env = dict(os.environ, **(extra_env or {}))
        process = subprocess.Popen(
            [self.binary, *arguments],
            cwd=cwd,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            start_new_session=True,
        )
        try:
            output, _ = process.communicate(timeout=self.timeout)
            return process.returncode, output
        except subprocess.TimeoutExpired:
            # The compiler starts the program it built; stop the whole group.
            os.killpg(process.pid, signal.SIGKILL)
            output, _ = process.communicate()
            return None, output

    def version(self) -> str:
        status, output = self.run(["--version"], ROOT)
        return output.strip() if status == 0 else "unknown"


def envelope(output: str) -> dict | None:
    """The JSON envelope in a command's output, whatever text surrounds it."""
    start = output.find("{")
    if start < 0:
        return None
    try:
        report, _ = json.JSONDecoder().raw_decode(output[start:])
    except json.JSONDecodeError:
        return None
    return report if isinstance(report, dict) else None


def tail(text: str, lines: int = 25) -> str:
    return "\n".join(text.strip().splitlines()[-lines:])


def format_problems(compiler: Compiler, algorithm: Algorithm) -> tuple[list[str], Step]:
    """Splits what `miri fmt --check` says into the author's part and the compiler's.

    A file that is merely not in canonical form is the author's to fix, so it
    is a structure problem. A file the formatter refuses or cannot finish is a
    compiler step that failed.
    """
    problems = []
    for path in (algorithm.solution, algorithm.tests):
        status, output = compiler.run(["fmt", "--check", path.name, "--format", "json"], algorithm.directory)
        report = envelope(output)
        if status == 0 and report is not None and report.get("ok"):
            continue
        if status is not None and report is not None and not report.get("diagnostics"):
            problems.append(f"{path.name} is not in canonical form: run `miri fmt {path.name}`")
            continue
        reason = "timed out" if status is None else "refuses the file"
        return problems, Step("fmt", False, f"`miri fmt` {reason}: {path.name}\n{tail(output, 40)}")
    return problems, Step("fmt", True)


def step_check(compiler: Compiler, algorithm: Algorithm) -> Step:
    for path in (algorithm.solution, algorithm.tests):
        status, output = compiler.run(["check", path.name, "--format", "json"], algorithm.directory)
        report = envelope(output)
        if status is None:
            return Step("check", False, f"{path.name}: `miri check` timed out")
        if report is None or not report.get("ok") or report.get("diagnostics"):
            return Step("check", False, f"{path.name}: `miri check` reports errors or warnings\n{tail(output, 40)}")
    return Step("check", True)


def step_test(compiler: Compiler, algorithm: Algorithm, name: str, env: dict[str, str]) -> Step:
    status, output = compiler.run(["test", "--verify-mir", "--format", "json", "."], algorithm.directory, env)
    if status is None:
        return Step(name, False, f"`miri test` did not finish within {compiler.timeout:.0f}s")
    report = envelope(output)
    tests = (report or {}).get("tests") or {}
    if status != 0 or report is None or not report.get("ok"):
        return Step(name, False, tail(output, 40))
    if tests.get("failed") or tests.get("ignored") or tests.get("rejectedFiles"):
        return Step(name, False, tail(output, 40))
    if tests.get("total", 0) < MIN_TESTS:
        return Step(name, False, f"only {tests.get('total', 0)} tests ran; the floor is {MIN_TESTS}")
    return Step(name, True)


def judge(compiler: Compiler, algorithm: Algorithm, run_device: bool) -> Verdict:
    verdict = Verdict(algorithm, structure=check_structure(algorithm))
    if verdict.structure:
        return verdict
    verdict.structure, formatted = format_problems(compiler, algorithm)
    if verdict.structure:
        return verdict
    verdict.steps = [formatted, step_check(compiler, algorithm)]
    # Without a GPU, a device program is formatted and checked; its tests run
    # in the device gate.
    if algorithm.device and not run_device:
        verdict.tests_deferred = True
        return verdict
    verdict.steps += [
        step_test(compiler, algorithm, "test", {}),
        step_test(compiler, algorithm, "heap-guard", {"MIRI_HEAP_GUARD": "1"}),
    ]
    return verdict


def header_costs(algorithm: Algorithm) -> dict[str, str]:
    """The `// Time:` and `// Space:` statements of the header comment, each on one line."""
    return {
        kind: " ".join(line.removeprefix("//").strip() for line in text.splitlines())
        for kind, text in COST_LINE.findall(read(algorithm.solution))
    }


def title(algorithm: Algorithm) -> str:
    return read(algorithm.task).splitlines()[0].removeprefix("# ").removesuffix(TITLE_SUFFIX).strip()


def render_catalog(algorithms: list[Algorithm]) -> str:
    ready = sum(1 for algorithm in algorithms if not algorithm.blocked)
    blocked = len(algorithms) - ready
    lines = [
        "# Catalog of Miri Algorithms",
        "",
        "<!-- Generated by `python3 tools/library.py catalog`. Do not edit by hand. -->",
        "",
        "Every algorithm and data structure in this library, written in the",
        "[Miri programming language](https://miri-lang.org), with its cost and the number of tests that pin it.",
        "",
        f"{len(algorithms)} algorithms: {ready} ready, {blocked} waiting on a compiler fix.",
        "",
    ]
    topics: dict[str, list[Algorithm]] = {}
    for algorithm in algorithms:
        topics.setdefault(algorithm.topic, []).append(algorithm)
    for topic, members in topics.items():
        lines += [f"## {topic.replace('_', ' ').capitalize()}", "", "| Algorithm | Time | Space | Tests | Status |", "|---|---|---|---|---|"]
        for algorithm in members:
            costs = header_costs(algorithm)
            tests = len(TEST_ATTRIBUTE.findall(read(algorithm.tests)))
            status = f"[blocked]({algorithm.directory.relative_to(ROOT).as_posix()}/{BLOCKED_FILE})" if algorithm.blocked else "ready"
            link = f"[{title(algorithm)}]({algorithm.directory.relative_to(ROOT).as_posix()})"
            lines.append(f"| {link} | {costs.get('Time', '')} | {costs.get('Space', '')} | {tests} | {status} |")
        lines.append("")
    return "\n".join(lines)


def command_catalog(_: argparse.Namespace) -> int:
    CATALOG.write_text(render_catalog(discover([])), encoding="utf-8")
    print(f"wrote {CATALOG.relative_to(ROOT)}")
    return 0


def resolve_compiler(argument: str | None) -> str:
    candidate = argument or os.environ.get("MIRI") or "miri"
    resolved = shutil.which(candidate)
    if resolved is None:
        sys.exit(f"no Miri compiler at `{candidate}`: pass --miri PATH, set $MIRI, or put `miri` on PATH")
    return resolved


MARKS = {"ready": "ok", "blocked": "blocked", "failed": "FAILED", "unblocked": "UNBLOCKED", "invalid": "INVALID"}


def explain(verdict: Verdict) -> list[str]:
    if verdict.outcome == "invalid":
        return [f"    - {problem}" for problem in verdict.structure]
    if verdict.outcome == "unblocked":
        return [f"    every step passes now: delete {BLOCKED_FILE} and regenerate the catalog"]
    if verdict.outcome == "failed":
        return [f"    [{step.name}] {line}" for step in verdict.failed_steps for line in step.detail.splitlines()]
    return []


def write_summary(verdicts: list[Verdict], version: str, stale_catalog: bool) -> None:
    target = os.environ.get("GITHUB_STEP_SUMMARY")
    if not target:
        return
    counts = {outcome: sum(1 for verdict in verdicts if verdict.outcome == outcome) for outcome in MARKS}
    revision = os.environ.get("MIRI_REVISION", "")
    lines = [
        "## Library gate",
        "",
        f"Compiler: `{version}`" + (f" at `{revision}`" if revision else ""),
        "",
        "| Ready | Blocked | Failed | Unblocked | Invalid |",
        "|---|---|---|---|---|",
        f"| {counts['ready']} | {counts['blocked']} | {counts['failed']} | {counts['unblocked']} | {counts['invalid']} |",
        "",
    ]
    for outcome, heading in (("failed", "Failed"), ("unblocked", "Unblocked"), ("invalid", "Invalid"), ("blocked", "Still blocked")):
        members = [verdict for verdict in verdicts if verdict.outcome == outcome]
        if not members:
            continue
        lines += [f"### {heading}", ""]
        for verdict in members:
            steps = ", ".join(step.name for step in verdict.failed_steps)
            lines.append(f"- `{verdict.algorithm.label}`" + (f" ({steps})" if steps else ""))
        lines.append("")
    if stale_catalog:
        lines += ["CATALOG.md is stale: run `python3 tools/library.py catalog`.", ""]
    with open(target, "a", encoding="utf-8") as summary:
        summary.write("\n".join(lines))


def command_check(arguments: argparse.Namespace) -> int:
    compiler = Compiler(resolve_compiler(arguments.miri), arguments.timeout)
    version = compiler.version()
    algorithms = discover(arguments.paths)
    if arguments.device:
        algorithms = [algorithm for algorithm in algorithms if algorithm.device]
        if not algorithms:
            print("no device program to judge")
            return 0
    if not algorithms:
        sys.exit("no algorithm found under the given paths")
    whole_library = not arguments.paths and not arguments.device
    print(f"compiler: {version} ({compiler.binary})")
    print(f"checking {len(algorithms)} algorithms with {arguments.jobs} workers\n")

    with ThreadPoolExecutor(max_workers=arguments.jobs) as pool:
        verdicts = list(pool.map(lambda algorithm: judge(compiler, algorithm, arguments.device), algorithms))

    for verdict in verdicts:
        failed = ", ".join(step.name for step in verdict.failed_steps)
        note = f" ({failed})" if failed and verdict.outcome == "blocked" else ""
        if verdict.tests_deferred:
            note += " (tests run in the device gate)"
        print(f"{MARKS[verdict.outcome]:>9}  {verdict.algorithm.label}{note}")
        for line in explain(verdict):
            print(line)

    strays = stray_entries() if whole_library else []
    for problem in strays:
        print(f"  INVALID  {problem}")
    stale_catalog = whole_library and (not CATALOG.exists() or read(CATALOG) != render_catalog(algorithms))
    if stale_catalog:
        print("\nCATALOG.md is stale: run `python3 tools/library.py catalog`")

    counts = {outcome: sum(1 for verdict in verdicts if verdict.outcome == outcome) for outcome in MARKS}
    print(
        f"\n{counts['ready']} ready, {counts['blocked']} blocked, {counts['failed']} failed, "
        f"{counts['unblocked']} unblocked, {counts['invalid']} invalid"
    )
    write_summary(verdicts, version, stale_catalog)
    broken = counts["failed"] + counts["unblocked"] + counts["invalid"] + len(strays)
    return 1 if broken or stale_catalog else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)

    check = commands.add_parser("check", help="run the gate")
    check.add_argument("paths", nargs="*", help="limit the gate to the algorithms under these paths")
    check.add_argument("--miri", help="the compiler to use (default: $MIRI, then `miri` on PATH)")
    check.add_argument("--jobs", type=int, default=os.cpu_count() or 4, help="algorithms judged at once")
    check.add_argument("--timeout", type=float, default=180.0, help="seconds one compiler command may take")
    check.add_argument("--device", action="store_true", help="judge only the device programs, running their tests (needs a GPU)")
    check.set_defaults(run=command_check)

    catalog = commands.add_parser("catalog", help="rewrite CATALOG.md")
    catalog.set_defaults(run=command_catalog)

    arguments = parser.parse_args()
    return arguments.run(arguments)


if __name__ == "__main__":
    sys.exit(main())
