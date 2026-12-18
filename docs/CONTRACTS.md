# Subsystem contracts — 0.2-draft

## Shared seam rules
Logical types below are language-neutral; integration chooses concrete interface in SIMON or a temporary prototype. Version=1; all guest binary values little endian. Machine owns clock, memory, device registry, inputs and arbitration; no component independently advances simulated time. No side-effecting observer read. Every device must offer deterministic reset, tick, peek, snapshot/restore and capability discovery. Machine snapshot version becomes 2 for the new ROM map; device MMIO ABI version remains 1. Reject snapshots/images declaring incompatible maps. Snapshot captures pending requests, arbitration pointers, clocks, registers, queues, RNG and device state; version and profile included. External media contents referenced by hash; writes checkpointed. Unknown version rejected, no silent conversion.

```text
Machine.reset(profile, rom_bytes, seed)
Machine.step(ticks:u64) -> tick:u64
Machine.enqueue_input(tick:u64, sequence:u64, kind, payload)
Machine.peek(region, address, length) -> bytes | fault
Machine.snapshot() -> versioned canonical state
Machine.restore(state) -> success | fault
Device.tick(tick, committed_inputs) -> requests, events
Device.request(op, address, size, data, requester) -> accepted | busy | fault
Device.complete(request_id, result, completion_tick)
Device.peek(offset, size) -> data | fault
Device.snapshot()/restore()
```

Inputs must be strictly future ticks relative to committed state; input order by (tick, sequence), duplicate sequence rejected. Same seed, image, profile, input log and tick count must yield byte-equivalent canonical state and AV streams. Host pause, render FPS and thread scheduling must not affect state. Host optimisations allowed only with equivalent observable semantics. Telemetry frame contains tick, actual counters, queue occupancy and stable source IDs; sampling may drop telemetry frames without modifying machine state. Missing counters display unavailable, not invented.

## MMIO common register header
All device apertures 4 KiB; each register u32 aligned. Read-only unless named. 00 DEVICE_ID, 04 ABI_VERSION=1, 08 CAPABILITIES, 0C STATUS (bit0 present, bit1 busy, bit2 fault), 10 IRQ_PENDING, 14 IRQ_ACK (write-one-to-clear), 18 ERROR (0 none); reserved reads zero, writes fault. Device IDs: 1 system, 2 NEXUS, 3 PRISM, 4 HARMONIC, 5 storage, 6 inputs, 7 AXIOM, 0x100+slot relay. Absent device discovery returns 0 ID and other reads zero; writes fault. Other offsets below are word-aligned. M0 scalar accesses only 16 bits; register low/high-half access merges writes for ordinary storage, command strobes act only on low-half write, device reads side-effect free except the documented requester-scoped tick latch; host peek is always side-effect free. A high-half write to command/IRQ_ACK faults. No host pointers in guest structures.

## System
20 PROFILE_ID (0 lab, 1 standard, 2 research, 3 super), 24 CORE_COUNT, 28 RAM_BYTES, 2C TICK_LOW, 30 TICK_HIGH (read low latches high for requesting context; peek not latch), 34 CORE_START_ID, 38 CORE_START_PC, 3C CORE_START (write 1 starts parked selected core; invalid/unaligned PC faults; reject running core). 40 CORE_STATUS_ID, 44 CORE_STATUS (0 parked, 1 running, 2 faulted). Timer, IRQ dispatch and DMA descriptor format beyond M1: open before OS boundary.

## NEXUS
20 TX_DEST, 24 TX_DATA (lower16), 28 TX_SEND (write 1 enqueues or busy with no mutation), 2C RX_COUNT, 30 RX_SRC, 34 RX_DATA, 38 RX_POP (write 1 consumes head or EMPTY fault). Mailbox registers context-selected by requester; reads inspect stable head; ordered delivery; no overwrite. 16 messages capacity per inbox, input backpressure propagated. Initial M1 transport may be packet-level reference; exact router microarchitecture must be established before quantitative congestion claims.

## PRISM
M2 first output: 20 FB_BASE (VRAM-relative aligned 2), 24 WIDTH, 28 HEIGHT, 2C STRIDE_BYTES, 30 FORMAT (0 INDEX8, 1 RGB565), 34 APPLY (write 1 validates bounds, staged until next vblank), 38 FRAME_COUNT. Invalid config faults and preserves active mode. Host consumes committed scanout as row-major bytes with dimensions, stride, format, tick. Default clear black. INDEX8 palette, sprite, raster/blitter/vector/geometry descriptors are extension contracts to freeze before respective milestones. Scanout output is real VRAM; compositor must not fabricate pixels.

## HARMONIC
M2 first output: 20 VOICE_SELECT (0..7), 24 TABLE_BASE (wave-RAM-relative, 512-byte aligned; 256 signed LE samples), 28 PHASE_INCREMENT (u32 per output sample), 2C GAIN (u16 0..65535), 30 PAN (u16 0 left, 65535 right), 34 CONTROL (write bit0 enable, bit1 reset phase). Active parameters apply at next sample boundary. At sample: index=phase>>24; fraction=phase & 0xFFFFFF; interpolate table[index] and table[(index+1)&255] using integer floor of weighted sum / 2^24; then phase wraps u32. Multiply sample by gain and pan factors, divide by 65535 twice truncating toward zero, sum eight voices in signed wide integer, clamp to [-32768,32767]. Output stereo i16 little endian. Disabled voice silent/frozen. Invalid base rejected. Wavetable writes visible on sample boundary following committed memory write. ADSR, filters, morphing, modulation and live input contract open before M4.

## Storage, inputs, AXIOM, RELAY
Enumerate only currently implemented devices. Block I/O, power-loss behaviour, input event encoding, network permission model, expansion descriptor signatures and numerical contracts must be decided before each implementation. No placeholder status claiming a working device.

## Integration boundaries and ownership
CPU exports architectural state / retire events; bus owns all memory; NEXUS owns its buffers; PRISM/HARMONIC consume shared scheduler and explicitly mapped RAM; OS accesses guest interfaces only; Observatory uses read-only host snapshots and explicit user debug commands. Immutable test vectors and fixture ROMs shared. Interface owner maintains versioned contract; integration reviews cross-boundary changes. Do not parallelise an extension until its seam and acceptance cases are frozen.

## Guest-language and OS seam
This is a separate ABI from host component interfaces. Freeze H16-1 instruction/ABI, executable format, boot manifest, trap/system-call, memory protection and interrupt protocols at the joint co-design gate. FLINT freestanding code must never implicitly call GLASS OS. Hosted libraries discover resource handles via namespace; data-plane uses bounded typed ports and leased buffers, not unbounded per-frame file copies. Kernel validates capabilities, bounds and ownership on every transfer. Raw MMIO requires granted supervisor/device authority; an explicit unsafe operation is not a permission escalation. Scheduler and media event ordering follows canonical guest ticks, not host wall clock. See FLINT.md and GLASS-OS.md.
