# FLINT — native systems language
Revision 0.2-draft | Design baseline, not a frozen grammar or implementation

## Purpose
FLINT is to Glass 88 what a foundational systems language is to a conventional computer: firmware, kernel, drivers, media libraries, applications, tooling and eventually its own compiler. SIMON is the separate host-side multimedia language used to create and observe the machine; it is not the guest kernel or a required guest runtime. The same FLINT semantics apply at boot, prompt and in a compiled application. Start programming without a disk or a graphical desktop.

**Simple things immediate; complex things possible; unsafe things explicit.** A creative API is a library over a small language, not another language or implicit operating system.

## Five cooperating foundations

| Foundation | Keep | Do not add |
|---|---|---|
| Procedural | functions, explicit control flow, typed hardware bindings | implicit global effects |
| Data-oriented | plain values, arrays, slices, predictable layout, explicit memory spaces | implicit heap objects |
| Functional | pure functions, immutable-by-default bindings, explicit effect boundaries | compulsory laziness, elaborate type-level machinery |
| Modular | modules, private data, small interfaces, composition | class hierarchy, multiple inheritance, virtual dispatch by default |
| Concurrent | structured tasks, bounded typed ports, explicit partitioned parallel loops | detached ambient tasks, implicit unbounded queues |

Declarative and reactive expressions arise from functions, typed streams and libraries; dataflow is a scheduler/library over the same tasks and ports. No duplicate concurrency mechanisms masquerading as paradigms. Introduce a new construct only when it closes a genuine expressiveness or performance gap and integrates with the rest.

## Machine-facing semantics (design commitments)
- Sized signed/unsigned integers (8, 16, 32 and eventually 48/64 where supported), bool, fixed-point and vector types. 16-bit word, 32-bit byte address; no host-sized int or pointer. Explicit checked integer conversion. Fixed point scale, arithmetic rounding and overflow policy are explicit types/operators, with separate wrapping and saturating operations; default checked arithmetic must trap/report rather than silently vary by build.
- Struct fields in declared order with ABI-documented alignment and padding; explicit packed layout allowed for binary interfaces, never assume misaligned hardware access. No unspecified layout in device descriptors. Arrays fixed length; slices are bounded views (pointer + count, concrete layout frozen with ABI).
- Local/shared/device/ROM address spaces represented in types or explicit handles; raw address construction/casts and volatile device transfers are visible operations. Privilege checked by the machine/OS, not by trusting source annotations. No implicit DMA, cache coherence, remote access or pointer conversion.
- Mutable binding and exclusive mutable access explicit. Borrowed views may not outlive storage. Immutable shared reads permitted; disjoint partitioned mutable views permitted. Choose the smallest provable lifetime/alias discipline; no commitment to reproduce Rust's borrow checker. Unproved raw-pointer alias claims require explicit unsafe boundary and retained hardware protections.
- No mandatory GC, scheduler or standard library in freestanding builds. Explicit allocator/arena/pool supplied when heap storage required. Predictable stack/static storage. Return a typed result for recoverable failure; traps for programmer/architectural violations; no hidden exception unwinding or allocation.
- Pure functions may only use inputs and pure calls; hardware/IO/state changes declared effects, including transitively called code. Exact effect notation open; no second general-purpose effect calculus.
- Limited compile-time constants/layout and typed reusable functions; begin with concrete functions, add compile-time specialization only if it improves code size or clarity. No unconstrained template language, implicit numeric promotions or automatic overloaded operators.
- Generated code is HELIX native, not JavaScript, WASM or a host callback. Compiler diagnostics expose source span, expected/actual types, operation and stable error ID, with structured output for agents. Compiler can report static allocation, memory regions, stack estimates and conservative instruction estimates where known; unknown must remain unknown.

## Concurrency and parallelism
One model: structured task scopes plus finite typed ports/borrowed buffers. Scope owns children and joins before borrowed resources disappear. No ambient detached task by default. Errors and cancellation propagate at defined cooperative boundaries to parent, which joins before releasing resources. Specify ordering and tie-breakers against guest ticks.

1. Concurrent tasks: interleaved work using typed capacity-limited channels. Sending to full port is explicit wait or try-result; empty receive idem. Scheduler suspends waiters rather than host busy-wait.
2. Parallel loops: explicit intent and data partition. Deterministic indexed partition and fixed combine order; initial implementation may execute serially, preserving output not performance. Parallel writable shared access only with disjoint regions or named synchronization/atomic operation. Physical placement remains an optional control.
3. Stream/dataflow: node activation by ready inputs/space for output; same ports, tasks and scheduler. Feedback requires declared delay / bounded buffering; reject cycles that cannot make progress when known. No promise arbitrary-program deadlock can be detected statically.
4. Hardware acceleration: explicit vector/concurrent intrinsics lowered to supported capabilities, software fallback where specified; no invisible remote execution or scheduling costs. Account for transfer, allocation and fallback. Pinning/affinity optional; correctness must not depend on processor count unless explicitly declared.

The language guarantees determinism for defined arithmetic and race-free tasks under the canonical scheduler and input log, not for arbitrary unsafe code or unrecorded external I/O. Wall-clock performance is separate. The guest maps tasks to HELIX/NEXUS through the runtime/OS, not magic in the compiler.

## Three working levels, same language
- Creative: ordinary media library helpers, e.g. `tone(440_Hz)`, `draw.circle(...)`. Helpers surface resource failure and expose the underlying handle.
- Engineering: create bounded streams, supply buffer pools, select placement, explicitly partition data, inspect timings.
- Hardware: freestanding code using typed addresses and explicit volatile word access, supervisor context and device capability; inspect emitted assembly.

Illustrative syntax (not frozen):
```text
fn square(x: u16) -> u32 pure {
    return widen(x) * widen(x)
}

var wave: i16[256]
wavetable.sine_into(wave)             // caller provides storage
let voice = audio.open_voice()?
voice.play(wave, hz(440))?

parallel for chunk in image.disjoint_tiles() {
    render(chunk, scene)
}                                    // scope joins its children
```
The same semantics must permit a manually managed MMIO buffer and explicitly scheduled output. Examples may not become functionality claims until tested.

## Interactive and compiled forms
ROM monitor starts tiny. Target: FLINT prompt compiles entered expressions, declarations and statements to instructions in guest-managed RAM, executes in a bounded session, prints the result; no artificial host evaluation. Same frontend/type checker and semantics as ahead-of-time programs. Prompt persistence is explicit session state. Ordinary user code runs unprivileged; maintenance mode deliberately selected, visible and bounded to virtual machine. OS enforces executable-memory rules, including write-then-execute transition for interactive compilation; ROM never overwritten. Stop/interrupt runaway code and recover prompt without reboot.

## Bootstrap plan
- FLINT-0 subset: literal constants, typed scalar arithmetic, locals, procedure call/return, branches/loops, fixed arrays and explicit loads/stores. Small parser, semantic pass, simple typed IR, emitter, linker map; no fancy optimization. Cross-compile on host to HELIX using frozen H16-1 ABI. Cross-compiler is not guest runtime.
- FLINT-1: functions/modules, structs/slices, explicit bounds and memory space handling, freestanding startup, hosted library, structured diagnostics; run independent codegen tests against reference instruction semantics.
- Native compiler: port compact front end and emitter to guest (prefer self-hosting in FLINT, measured), then ROM-link compiler and essential kernel. Test direct diskless prompt and reproducible source-to-ROM image. No bootstrapping circularity: stage0 assembler and host cross-compiler remain trusted build tools, stage1 cross-compiled compiler, stage2 optional self-rebuild comparison. Do not promise fit or self-hosting until measured.
- Parallel/media layer only after port/scheduler contracts: sequence → explicit parallel loop → typed stream, test real code from FLINT across profiles. Generic/pure optimization follows evidence, not speculation.

## Acceptance
Golden source/diagnostic/assembly/binary cases, malformed input, fixed width overflow, alias/lifetime violations, alignment/volatile memory cases, freestanding linker with no OS symbols, compiler calls/returns against reference CPU, deterministic serial/parallel output, bounded queues and cancellation, exact guest trace of interactive compilation, image and workspace sizes. Generate structured diagnostics, resource manifests and replay evidence. No claim of compiler completeness until executable tests pass.
