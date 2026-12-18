# Glass 88

**An experimental 16-bit parallel multimedia computer from a future that never happened.**

A Toolglass project: an original virtual computer, designed in the spirit of late-eighties research workstations and informed by later computing ideas. Its software, graphics, sound and instrumentation are real computations, not a simulation of an attractive dashboard.

Status: design baseline 0.2-draft (18 December 2026). No hardware emulator, FLINT compiler or OS is implemented yet.

- [System specification](docs/SYSTEM.md)
- [Architecture reference](docs/ARCHITECTURE.md)
- [Subsystem contracts](docs/CONTRACTS.md)
- [FLINT language design](docs/FLINT.md)
- [GLASS OS design](docs/GLASS-OS.md)
- [Co-design and ROM decision](docs/CODESIGN.md)
- [Implementation and acceptance plan](docs/BUILD.md)
- [Agent instructions](AGENTS.md)
- [Executable scalar oracle and vectors](conformance/README.md)

The host implementation is intended to exercise Toolglass's developing multimedia language (SIMON). No host language or runtime dependency is frozen until its capabilities are verified. FLINT is the separate native guest systems language: firmware, kernel, drivers, programs and eventually its own compiler. GLASS OS combines namespace-based resource discovery with low-latency shared-buffer media. A 2 MiB immutable system ROM is the diskless boot target. A small portable Python oracle defines independent expected results, not the production emulator.

The repository is publicly visible; no open-source licence has been selected. Redistribution and third-party reuse require permission until a licence is adopted. Do not assume third-party assets or source may be redistributed.
