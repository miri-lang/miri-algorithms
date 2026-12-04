# Case conversion in Miri

Write three functions that rewrite a name in a different case style, also
called converting between snake case, camel case and title case:

- `to_snake_case(text)` returns the words in lower case joined by underscores:
  `parse_http_response`.
- `to_camel_case(text)` returns the first word in lower case and every further
  word capitalised, joined without separators: `parseHttpResponse`.
- `to_title_case(text)` returns every word capitalised, joined by single
  spaces: `Parse Http Response`.

A capitalised word has its first character in upper case and the rest in
lower case. Each function accepts a name written in any of these styles, or in
kebab case (`parse-http-response`), Pascal case (`ParseHttpResponse`) or plain
words, and all of them split it into the same words:

- A space or other whitespace, an underscore and a hyphen separate words.
  Separators that repeat, or stand at the start or the end, produce no empty
  words.
- A word also ends where the case changes: before an upper-case letter that
  follows a character not in upper case (`parse|Response`, `version2|Update`),
  and before the last capital of a run of capitals that a lower-case letter
  follows (`HTTP|Server`). A run of capitals is otherwise one word (`ID`).
- Upper and lower case are those of the letters themselves, in any script:
  `ÉcoleNormale` splits as `École` and `Normale`, `ПриветМир` as `Привет` and
  `Мир`. Characters without case, digits, ideographs and emoji, never start a
  word by themselves: they stay in the word they follow.

A text with no words, empty or made of separators only, gives the empty text.
Each function runs in time linear in the length of the text.

---

Solution: [`case_conversion.mi`](case_conversion.mi) · Tests: [`case_conversion_test.mi`](case_conversion_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
