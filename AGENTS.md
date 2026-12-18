# Glass 88 — agent routing

Read README, SYSTEM, ARCHITECTURE, CONTRACTS, CODESIGN, FLINT, GLASS-OS and BUILD in that order. The revision is a proposed engineering baseline, not evidence of a working machine. Build only the assigned milestone.

- Preserve deterministic ticks, exact integer semantics, explicit memory ownership and real telemetry.
- Guest hardware, FLINT, GLASS OS, host SIMON and instrumentation have distinct boundaries; the HELIX/FLINT/OS ABI is co-designed at M0.5. No hidden host acceleration or host access from guest code.
- Keep the scalar reference and implementation independent. Run python3 -m unittest discover -s conformance -v from repository root.
- Do not silently extend ISA, bus, ABI or guest-visible device contracts. Propose a versioned decision with tests and migration impact; wait for integration acceptance before depending on it.
- One owner per subsystem and shared contract. Make changes on separate branches; integration owns shared interfaces and merge. Do not overwrite another agent's work.
- Use original designs and assets; inspect licences before reuse. No purchases or external deployment without authority.
- Report commit, tests, actual versus expected, limitations and unresolved decisions. No fabricated telemetry or claims of measured performance.
