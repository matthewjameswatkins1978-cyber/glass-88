# Implementation roadmap and acceptance
Revision 0.2-draft

## Mission GLASS88-BOOT-001
Objective: prove a real deterministic guest execution path, not a mock dashboard. Authority: implement and test the local prototype; no purchases, public release, or architecture contract changes without review. Host language SIMON is developing: inspect its actual compiler/runtime capabilities, record version and constraints. If unsuitable for first slice, propose portable temporary reference implementation and port strategy; do not fork language or claim SIMON support. Finish M0 before commissioning parallel implementation; perform joint HELIX/FLINT/OS gate M0.5 before freezing H16-1 or a production guest compiler. Separate architecture judgement from implementation evidence.

## Gates
| Gate | Required evidence |
|---|---|
| M0 Scalar | assemble/load small ROM, reset, run, store result to scratchpad, HALT and inspect real trace; all scalar opcode, reserved encoding, alignment, OOB, ROM write, R0 tests; same input/state hash across repeated steps and snapshot/restore |
| M0.5 Co-design | H16-1/ABI and FLINT-0 executable subset freeze; host cross-compiler compiles real native functions and memory examples; call/return and stack round trips, traps and reference disassembly; protection and ROM boot contract reviewed before OS work |
| M1 Four cores | core start, bounded messages, FIFO, backpressure and deterministic simultaneous requests; reproducible communication demo; no deadlock under tested saturating traffic; router costs documented |
| M2 AV | guest writes RGB565 framebuffer and waveform to real device memory; captures pixel hash and stereo PCM hash; 60 video and 48,000 audio events per virtual second; invalid config does not corrupt active state |
| M3 Scale | same guest program across 1/4/16/64 tiles, shared memory limits and bandwidth actually enforced; measured host throughput and observable utilisation; no real-time promise until measured |
| M4 Media | freeze then implement raster/blitter/sprites, vector and triangle rasterizer, sound envelope/modulation; compare deterministic goldens, clip/overflow boundaries and sound aliasing tests |
| M5 OS / FLINT ROM | isolated kernel, namespace and typed ports, bounded stream loan, guest-native FLINT compiler/REPL, diskless boot from real ROM <=2 MiB, compile/run hardware and multimedia examples using only guest CPU; invalid access, crash containment, storage integrity, reproducible ROM build and deterministic replay |
| M6 Observatory | actual live telemetry, pause/step, memory inspection, waveform, framebuffer, network and pipeline views; instrumentation off/on yields identical state/PCM/pixels; survives guest fault |
| M7 Research | vector/threading/FLOW, AXIOM, advanced graphics and network clustering only following focused contract reviews and benchmarks |

## Agent work packages after M0
HELIX (CPU, assembler, independent decode tests); NEXUS (mesh); PRISM (raster then enhanced engines); HARMONIC (sound); System (clock/bus/ROM/peripherals); FLINT (compiler/ABI, ROM environment); OS (guest, co-design with FLINT); Observatory (host visualisation); Integration (contract/version ownership, CI, cross-subsystem verification). Independent branches and fixture-backed development; no competing modifications to shared contracts. The lead owns sequencing and merge, independent inspector checks evidence. Each packet references this commit and exact milestone, expected interface, allowed files and tests.

## Verification floor
Run python3 -m unittest discover -s conformance -v. Initial executable oracle only tests defined scalar mathematics and sample/clock rules; it is not emulator conformance. Subsequent agents must run golden vectors against actual implementation via an adapter, not just rerun the oracle. Add randomized differential testing with recorded seeds, illegal encodings, guard memory, deterministic scheduling, boundary arithmetic and AV goldens. Compare full-state hashes on replay. Performance report host hardware/OS/runtime, profile, workload, simulated ticks/sec, real-time ratio, memory and telemetry-on/off. Explicit fail if an acceptance item unimplemented. No fabricated screenshots/readings.

## Decisions to close before extensions
- H16 extended encoding, pipeline and exception/interrupt ABI; memory protection and atomic operations.
- Physical NEXUS wire format, latency, deadlock avoidance, collectives.
- Precise DMA, storage, device discovery capability bits and arbitration under simultaneous AV load.
- Graphics command descriptors, raster timing/priority, clipping, texture/depth rules and bandwidth.
- Audio ADSR, filters, interpolation modes, MIDI queue and synchronized capture.
- OS executable format, ABI, filesystem and namespace implementation; network threat model.
- SIMON capability proof, FLINT compiler bootstrap strategy, native ABI, ROM linked-size budget and reproducible image build, licence selection, original visual assets.

Historical and contemporary prior-art scouting is required before freezing each extension: investigate appropriate mechanisms and licences (ARM/MIPS, transputers, Cray/vector/DSP, arcade/workstation graphics, Plan 9/BeOS/NeXTSTEP/Oberon/QNX). Record links, tradeoffs, evidence and reuse decisions. No requirement to recreate any existing hardware or software exactly.

## Demonstrators
Genesis (parallel artificial life), Cathedral (3D), Harmonic Laboratory (synthesis), Deep Field (fractal computation), Orrery (orbital simulation). Start with one tiny guest ROM that draws a pattern and sounds a note. The demonstrations are future work, not screenshots to simulate.

## Joint commissioning constraint
One lead owns the H16-1/FLINT/GLASS OS ABI decision ledger; other teams implement only frozen seams. Add independent compiler-generated machine-code differential vectors. ROM acceptance measures linked image bytes, compiler workspace/peak RAM, boot ticks, compile ticks and generated code size. Boot without disk or host-side compiler services; execute a typed FLINT expression, procedure, safe array operation, authorized hardware action and parallel task, report actual guest trace. Early ROM monitor may be assembly and need not implement FLINT before M0.5/M5.
