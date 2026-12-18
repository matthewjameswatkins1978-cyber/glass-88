# Architecture reference — bootstrap normative subset
Revision 0.2-draft. The following subset is deliberately small enough to validate before freezing extensions. All numeric constants are proposed decisions subject to design review; change via explicit versioning, never by accident.

## Execution and representation
Byte-addressed, little-endian; unsigned 16-bit words; signed two's-complement interpretation when specified. PC and addresses u32. Instruction words aligned to two bytes. R0 reads zero, writes discarded. R1–R31 wrap mod 65536. Register pair Pn is R(2n) low, R(2n+1) high; P0 reserved (R0 cannot store low). PC starts at ROM base, privileged boot context; other contexts parked. For scalar prototype all cores except core 0 parked on reset. Reset zeroes RAM, devices, GPRs, counters. No floating-point host dependence in baseline.

## Address map (per core, disjoint ranges)
| Start | End inclusive | Resource |
|---|---|---|
| 00000000 | 0000FFFF | private scratchpad |
| 10000000 | 17FFFFFF | shared RAM aperture (installed size only) |
| 20000000 | 20FFFFFF | PRISM VRAM |
| 21000000 | 211FFFFF | HARMONIC wave RAM |
| F0000000 | F0000FFF | system MMIO |
| F0001000 | F0001FFF | NEXUS MMIO |
| F0002000 | F0002FFF | PRISM MMIO |
| F0003000 | F0003FFF | HARMONIC MMIO |
| F0004000 | F0004FFF | storage MMIO |
| F0005000 | F0005FFF | input/MIDI MMIO |
| F0006000 | F0006FFF | AXIOM MMIO (absent initially) |
| F0010000 | F0013FFF | RELAY slots (4 x 4 KiB) |
| FFE00000 | FFFFFFFF | system ROM (2 MiB) |

Unmapped addresses and absent RAM fault; no wrap across regions. 16-bit access requires 2-byte alignment; 32-bit bus transactions require 4-byte alignment. ROM writes fault. DMA addresses are validated against installed physical ranges and permissions; DMA cannot access private scratchpads until an explicit core-address descriptor extension. No executable MMIO.

## Compact scalar encoding H16-0
One little-endian word, bits 15:12 opcode and remaining fields as specified. Compact GPR fields select R0–R15; other encodings reserved. Every unsupported encoding traps precisely at original PC without side effect. NPC=PC+2 modulo 2^32 unless otherwise stated.
| op hex | mnemonic | bits 11:8 /7:4 /3:0 | semantics |
|---|---|---|---|
| 0 | SYS | sub / 0 / 0 | sub=0 NOP, 1 HALT (parks context), others illegal |
| 1 | MOV | d/s/0 | Rd=Rs |
| 2 | ADD | d/a/b | Rd=Ra+Rb |
| 3 | SUB | d/a/b | Rd=Ra-Rb |
| 4 | AND | d/a/b | bitwise AND |
| 5 | OR | d/a/b | bitwise OR |
| 6 | XOR | d/a/b | bitwise XOR |
| 7 | ADDI | d/a/imm4 | Rd=Ra+signextend(imm4) |
| 8 | LDI | d/imm8 | Rd=zeroextend(imm8) |
| 9 | LD16 | d/p/offset4 | Rd=read16(Pp+2*signextend(offset4)) |
| A | ST16 | s/p/offset4 | write16(Pp+2*signextend(offset4),Rs) |
| B | BZ | s/disp8 | if Rs=0 NPC=PC+2+2*signextend(disp8) |
| C | BNZ | s/disp8 | if Rs!=0 same displacement |
| D | MUL | d/a/b | low16(Ra*Rb) |
| E | SHIFT | d/a/mode | mode 0 SHL1, 1 logical SHR1, 2 arithmetic SHR1; others illegal |
| F | EXT | reserved | entire range reserved for later 32-bit instruction formats; illegal in H16-0 |

LD/ST p must be 1..15; effective address checked for 32-bit overflow rather than wrapping. MOV reserved field must be 0. SYS reserved low byte zero. Arithmetic source reads occur before destination writes. No status flags yet; branches on zero. HALT advances PC then parks. Trap records faultPC and cause, parks context in bootstrap; future OS trap vectors versioned separately.

## Time and arbitration
Master tick unsigned 64-bit, 40,000,000 ticks/virtual second. Headless step(N) advances exactly N ticks independent of host clock. Phase order: scheduled inputs → device completions/interrupt latch → scalar issue → memory/device request arbitration → commit → telemetry. A granted operation becomes visible at its documented completion tick, never via host timing. Bootstrap single in-flight instruction/core, scalar ALU/branch/NOP/HALT completes at issue tick end; MUL three ticks; scratchpad reads/writes two ticks; shared and MMIO four ticks after grant. One shared 32-bit transaction grant/tick; simultaneous contenders round-robin by ascending core ID from last grant+1; pointer initial 0; per-core local scratch independent. Core cannot issue next instruction until previous commit. Instruction fetch from local or ROM included in baseline operation cost; shared-RAM execution deferred until fetch arbitration is defined. Five-stage pipeline, four contexts and vector unit are future extensions, not silently implied by this baseline.

Audio and video use integer phase accumulators: each tick add rate; when phase >= master rate subtract master rate and emit event. Exactly 48,000 sample frames and 60 frame boundaries per 40M ticks; initial phase=0. Scanline scheduler later uses analogous rational accumulator. Device queues finite; busy/retry is explicit. Full guest timing and CPU pipeline are not frozen beyond bootstrap.

## NEXUS direction
Row-major tile IDs; x grows east, y south. Source-routed not needed: deterministic XY routing (east/west then north/south). Proposed 16-bit flits, one flit/link/tick, finite per-direction queues (8 flits). Baseline messages exactly one u16 payload, one destination core ID; host reference can test as packet abstraction before fixing header/flit encoding. Reliable FIFO per source/destination, explicit backpressure, no drop or duplicate, no instant remote writes. Delivery ordering stable by destination then arrival tick then source ID. Thread blocking and multicast/reduce/barrier semantics must be frozen and deadlock-tested before extension. No host sockets in mesh.

## Numerical extensions
Q1.15 signed multiply product exact in 32 bits; MAC accumulation signed 48 bits, saturating or wrapping only as named instruction specifies. Vector width eight u16 elements, lane mask explicit, lanes ordered low to high. AXIOM precision, rounding, NaN, exceptions and cost open. No host float results in conformance-critical device paths until fixed.

## Boot / protection
M0 ROM image loaded by host at 0xFFE00000; reset PC = 0xFFE00000. The ROM expansion changes the previous draft reset address; all fixtures must use the revisioned base. Its bytes are immutable and hashable. All external data recorded and consumed at tick boundaries. M0 trusted supervisor only; GLASS OS milestone requires user/supervisor mode, system-call/trap ABI, page/capability mapping and DMA isolation decision first. No guarantee of guest isolation until those tests pass.

## Native-language co-design gate
H16-0 remains the tiny scalar proving subset. It is **not** a sufficient general-purpose compiler target. Before a production FLINT backend or guest kernel, freeze an H16-1 extension and ABI together: full register access and address formation, byte loads/stores, indirect branch/call/return, stack convention, comparisons/shifts, traps/interrupt return, instruction-fetch and executable memory rules, ordering/atomics, protection and system-call convention. Define paired register alignment, caller/callee saves, argument/return layout, stack alignment, aggregate and MMIO rules, exact latency and fault semantics. Distinguish what needs an instruction from what is economical as a library. Prototype compiler-generated calling/stack and interrupt examples against the CPU oracle; do not change H16-0 encodings silently. See CODESIGN.md.
