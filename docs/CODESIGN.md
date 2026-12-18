# HELIX-16 / FLINT / GLASS OS co-design
Decision GLASS88-ADR-002 | 0.2-draft | 18 December 2026

## Accepted direction
Matthew has approved an AI-first native foundational language, Plan 9/BeOS-oriented OS and diskless boot environment. Design these as one guest platform. SIMON remains the intended host-side implementation. Remove mechanisms that do not integrate; favour small, explicit, testable semantics rather than recreating C++ complexity.

The 0.1 draft ROM is expanded from 512 KiB to **2 MiB**. This is a target with a hard image capacity, not a claim that a kernel/compiler already fits. The previous draft's base address FFF80000 is superseded by FFE00000. End inclusive FFFFFFFF. Reset PC FFE00000; boot core 0, others parked. Little-endian, RX ROM, writes fault. All ROM manifests, binaries, snapshots and examples must identify map revision 2; no old binary compatibility promise during preimplementation draft.

## ROM planning budget (not fixed partition ABI)
| Component | Budget KiB |
|---|---:|
| Reset, diagnostics, recovery, monitor/assembler | 128 |
| Minimal GLASS OS kernel and scheduler | 384 |
| Native FLINT compiler and prompt | 768 |
| Essential drivers, media and console services | 512 |
| Essential FLINT libraries | 128 |
| Manifest, lookup tables and growth reserve | 128 |
| Total | 2048 |

Only the full mapped capacity is binding at this stage. Linker may revise internal allocation, provided measured image size <= 2 MiB, all vital diskless functions remain and boot vector is at base. Compiler mutable workspace/stack, process tables, JIT output and runtime queues consume RAM, not ROM. ROM contains code, immutable data, boot manifest and recovery; no writable NOR-flash behaviour or host compiler calls. Use a deterministic padded image/manifest with SHA-256 and map revision as host metadata; unsigned development ROM accepted only in explicit development profile, signing/trust policy separate from this prototype. Guest kernel validates module/image bounds and ABI when loading. The full desktop, advanced compiler optimisation, extras and applications are separately loadable. If budgets fail, simplify or reorganize optional features; do not silently increase ROM.

## Boot stages
1. M0: tiny assembly ROM at reset base; diagnostic writes then parks. No OS claim.
2. M0.5: compiler and ABI proof using host cross-compiler; real native functions and instruction-level trace. No ROM-native compiler claim.
3. M5: actual kernel and essential drivers, native FLINT compiler/REPL in immutable ROM. Boot with no storage; normal prompt executes unprivileged generated guest code in RAM; maintenance monitor explicitly invoked; full desktop optional. Test image size and error recovery. Reproducible build includes exact source/compiler hashes and link map.

## Joint contract gate before H16-1
Do not freeze extension encoding solely from CPU preference. Lead and independent verifier compare:
- Tiny compiled programs: nested calls, recursion within bounded stack, array indexing, typed volatile access, signed comparisons, 32-bit addressing. Decide ABI registers/pairs, call convention, relocations, pointer/alignment arithmetic and instruction extensions after measuring generated sequences.
- Kernel cases: timer interruption, precise fault/return, context switch, supervisor mode, capability/region mapping, bounded messaging, atomics and ordering. Resolve privilege, executable RAM, shared access and DMA before guest isolation.
- Multimedia case: typed stream with explicit buffer ownership, bounded mailbox operations and sample/frame clocks. Distinguish compiler intrinsics, runtime libraries, kernel operations and actual hardware instructions.
- Compiler footprint: source parsing, IR and codegen RAM budget; stage0/1 bootstrap path. Determine whether advanced features belong in optional libraries instead of ROM language core.

Gate deliverable: versioned instruction encoding and semantics, ABI, register/stack/trap/interrupt contracts, executable/ROM format, compiler subset and executable vectors, independently reviewed against initial examples. Keep H16-0 semantics, change ROM base only as declared; extensions occupy reserved encoding. Avoid hidden whole-machine scheduling or resource transfer in convenience APIs. Design can revise based on evidence; record deviations before implementation.

## Prior-art scouting (mechanism-level, no copying)
- [Plan 9: The Use of Name Spaces](https://9p.io/sys/doc/names.html): process-scoped naming and composition. Adopt discovery/control, not mandatory bit-for-bit 9P or Unix compatibility.
- [BeOS Be Book: BBuffer](https://www.typewritten.org/Manual/Be/BeOS/R4/Be%20Book/The%20Media%20Kit/Buffer.html) (archived vendor docs): media descriptors referring to reusable shared blocks. Adapt to explicit leases, finite pools, guest ticks and deterministic ordering; no copied API.
- [TempleOS HolyC reference](https://www.moderntelepathy.com/labs/templeos/site/docs/holyc/): interactive compilation and explicit sized types motivate the native prompt. Secondary technical reference; validate with original source before adopting any further mechanism. Do not adopt unrestricted privilege.
- C, Zig, Odin, Rust, Occam, Smalltalk and Forth are candidates for further mechanism-level scouting (freestanding execution, explicit allocation/layout, ownership, typed communication, interactive tooling). No claim of code reuse or finalized syntax. Research actual primary documentation and licences before borrowing implementation.

These sources inform design, not permission to copy code, visual assets or interfaces. Contributions must be original or demonstrably appropriately licensed; repository licence remains undecided.
