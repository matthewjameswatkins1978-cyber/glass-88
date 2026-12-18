# GLASS OS — architecture
Revision 0.2-draft | Original operating system, not a clone

## Goal
An industrial-quality parallel multimedia environment designed to feel as approachable as a home computer. The main complexity stays inside compact, inspectable services; the user can bypass convenience layers when necessary. BeOS and Plan 9 are the principal influences, with a small message-passing kernel and an interactive native FLINT environment. Guest system is separate from host Observatory; a guest crash must not disable host inspection.

## Five primitives
| Primitive | Responsibility |
|---|---|
| Process | protection domain, bounded resources, tasks, fault isolation |
| Port | capacity-limited typed messages, readiness and cancellation |
| Namespace | per-process map from path to resource/service handle |
| Stream | negotiated format, timestamped descriptors, leased buffer pool |
| Clock | canonical virtual tick and explicit derived media timelines |

Kernel owns protection, scheduling, interrupt/clock delivery, handle validation and buffer mapping. Drivers and services outside kernel where practical; boot subset may be linked into ROM but maintain boundaries. No assumption that a message passing API alone provides isolation. Exact protection mechanism/ABI must be established with HELIX co-design gate before user-mode execution.

## Namespace: control plane
Use Plan 9's process-local resource naming and mounting idea, not strict 9P compatibility. Path resolution returns a capability handle with type, rights and lifetime. Names locate resources, not grant authority. Parent explicitly delegates handles; no accidental ambient access to all hardware or remote services. Mounts local by default; authenticated remote namespaces much later. Example paths:
- /dev/harmonic/voice/3 (discover, configure, schedule).
- /dev/prism/scanout/0 (configure, frame events).
- /proc/self/status (inspect authorized own state).
- /media/graph (connect endpoints).
A simple command can find the default output device; an engineering application can choose a particular one. Privileged debugger and host remain distinguishable.

## Media data plane
A file-like control interface is useful, but copying every media frame through a filesystem server is not. Use bounded shared buffers with lease descriptors passed through ports. Descriptor identifies buffer handle, offset, length, format, sequence, presentation tick and generation; precise binary layout versioned later. Kernel validates ownership, bounds, permissions and format. Pool preallocated at connection; producer obtains exclusive writable lease, fills then publishes; consumer reads immutable loan, returns on release; fanout uses counted read leases, buffer recycled only after all release. Copy-on-write must be explicit. Ownership transitions deterministic; stale generation rejected. Process death/scope cancellation reclaims all leases after pending device operations settle. No allocation in real-time callback by default; no promise of hard real-time externally.

Control and data cost remain visible. Connection negotiates type, sample rate, channel layout, buffer capacity, latency and overload policy. Default audio underrun emits silence and event; overrun follows explicit block/reject policy (audio capture may have explicit drop+counter); video may present most recent completed frame or report repeat, never invented data. Finite queues; producer waits or receives failure, no infinite growth. Backpressure not delivered as an unsafe blocking call in the audio deadline path. Clock conversions use rational ticks, not accumulated float time.

Initial media graph: oscillator -> filter/mixer -> HARMONIC output; video source -> PRISM presentation; optional monitor observes existing data without altering graph state. One typed port/control model supports all media streams.

## Scheduling
Small deterministic scheduler driven by HELIX tick and interrupts. Runnable tasks chosen by documented priority and stable order; bounded quantum for ordinary work, admitted time-sensitive media work with measured resource budget, deadline miss observable. Policy/quantum finalized through reference tests before freezing. Idle work yields. Avoid promise of deterministic instruction traces across multiple distinct profile sizes; defined results across profiles, deterministic replay within one profile. Thread placement initially explicit or deterministic scheduler; later optional locality-aware policy only with documented costs. NEXUS handles real inter-tile messages; local shared buffers do not silently become network-coherent memory.

## User experience
Boot straight to FLINT prompt without disk, then open graphical environment when installed. One consistent interface for exploring resources, editing native code, playing a sound, drawing, connecting streams or inspecting hardware. A small set of commands and ordinary FLINT libraries can expose defaults; no shell/scripting-language fragmentation. Original charcoal desktop with compact menus, windows, small icons, amber/cyan instrument palette. Observatory remains separate, read-only by default, actual counters and explicit debugger commands only. A maintenance mode offers bare-metal monitor with visible authority and guest-only access.

## Storage and network
Journaled metadata, typed attributes, simple files and named services; choose concrete on-disk format with consistency/recovery proofs before implementation. Boot ROM needs no disk. Disk-loaded modules must be validated and versioned. No host filesystem/device/network access without explicit mediated permission. Distributed resource names and clustering are future work: authentication, delegation, cancellation, timeout, partition behaviour and version agreement first; no transparent promise that remote latency is local.

## Acceptance
- Guest boot from ROM and native FLINT interaction with no disk.
- Process isolation, invalid handle/access rejection, namespace modifications scoped to process, deterministic port full/empty paths.
- Structured cancellation and process crash release buffers/handles; invalid and stale loan rejected; queue never grows beyond negotiated capacity.
- Repeatable media graph with known PCM/pixel hashes and deadlines/underruns derived from actual state; check observer off/on, fanout and slow consumer.
- Kernel and user ABI conformance; malformed executable/driver request rejected; supervisor recovery distinct from ordinary prompt.
- Document exact linked size, workspace RAM, tick costs and limitations. No OS compatibility or real-time claims beyond evidence.
