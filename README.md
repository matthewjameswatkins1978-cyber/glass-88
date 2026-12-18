# Glass 88

**An experimental 16-bit parallel multimedia computer from a future that never happened.**

A Toolglass project: an original virtual computer, designed in the spirit of late-eighties research workstations and informed by later computing ideas. Its software, graphics, sound and instrumentation are real computations, not a simulation of an attractive dashboard.

Status: design baseline 0.1-draft (18 December 2026). No hardware emulator or OS is implemented yet.

- [System specification](docs/SYSTEM.md)
- [Architecture reference](docs/ARCHITECTURE.md)
- [Subsystem contracts](docs/CONTRACTS.md)
- [Implementation and acceptance plan](docs/BUILD.md)
- [Agent instructions](AGENTS.md)
- [Executable scalar oracle and vectors](conformance/README.md)

The host implementation is intended to exercise Toolglass's developing multimedia language (SIMON). No host language or runtime dependency is frozen until its capabilities are verified. A small portable Python oracle defines independent expected results, not the production emulator.

The repository is publicly visible; no open-source licence has been selected. Redistribution and third-party reuse require permission until a licence is adopted. Do not assume third-party assets or source may be redistributed.
