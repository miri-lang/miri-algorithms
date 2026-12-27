# GPU n-body step in Miri

The n-body problem, also called the gravitational N-body problem or an N-body
simulation, asks where a set of bodies moves when each one pulls on every other
by gravity. Each step of the simulation works out every body's acceleration from
all the others, then moves the bodies a short time forward. The accelerations of
different bodies are independent, so a graphics processor can give each body its
own thread. Write it in the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming.

The task is one function on fixed-size arrays of 32-bit floats, which runs on
the device, for bodies in the plane. The number of bodies `Bodies` is a value
parameter, and each body has a position (x and y), a velocity (x and y) and a
mass, held in parallel arrays:

- `device_n_body_step(position_x, position_y, velocity_x, velocity_y, mass,
  time_step, softening)` advances the bodies by one step of length `time_step`
  and returns the tuple of the four arrays (position x, position y, velocity x,
  velocity y), each with `Bodies` entries.

Gravity has unit strength. The pull of body `j` on body `i` is
`mass[j] * (dx, dy) / (r² + softening²)^(3/2)`, where `(dx, dy)` runs from body
`i` to body `j` and `r` is their distance. The softening must be positive: it
keeps the pull finite when two bodies come close, and it makes a body's pull on
itself exactly zero. Two bodies in the same place therefore feel no pull and
stay where they are. A time step of zero changes nothing.

Each step is a semi-implicit Euler step. The velocities are first changed by the
accelerations at the current positions, and the positions then move by the new
velocities. The step is two launches: the first writes the velocities and reads the
positions and masses, and the second writes the positions and reads the
velocities, so no thread reads a value that another thread writes in the same
launch.

The arrays passed in are never changed. The total momentum, the sum of mass
times velocity along each axis, is conserved by the pull, since each pair of
bodies pulls on each other equally and oppositely. A step therefore keeps it
constant except for rounding, which is the check the tests make.

The cost is O(n²) pair interactions per step, one per ordered pair of bodies,
and O(n) memory on the device for the bodies. Each launch has one thread per
body, and each thread loops over all the bodies.

---

Solution: [`device_n_body_step.mi`](device_n_body_step.mi) · Tests: [`device_n_body_step_test.mi`](device_n_body_step_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
