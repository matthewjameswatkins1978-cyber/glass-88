# Glass 88 — System specification
Revision 0.2-draft | 18 December 2026 | Toolglass | Design authority: Matthew Watkins

## Product definition
Original programmable virtual parallel multimedia workstation. An alternative 1988, not a replica or a claim about real hardware feasibility. Native 16-bit integer compute, 32-bit addresses, wider numerical units. Fixed, meaningful resource constraints. Historical design influences: ARM/Archimedes and MIPS load/store economy; transputer messaging; vector and DSP machines; Amiga raster control; arcade sprite systems; early polygon workstations; NeXTSTEP, Plan 9, BeOS, AmigaOS, Oberon and microkernels. Modern mechanisms are permitted if coherent. Source/license research remains a pre-implementation task; these are design inspirations, not copied designs.

## Profiles
All use same ISA and hardware discovery, no hardcoded core counts.
| Profile | Tiles | Cores | Shared RAM | Local RAM total | Graphics | Wave RAM |
|---|---:|---:|---:|---:|---:|---:|
| Laboratory | 1 | 4 | 32 MiB | 256 KiB | 16 MiB | 2 MiB |
| Glass 88 | 4 | 16 | 32 MiB | 1 MiB | 16 MiB | 2 MiB |
| Research | 16 | 64 | 64 MiB | 4 MiB | 16 MiB | 2 MiB |
| Super | 64 | 256 | 128 MiB | 16 MiB | 16 MiB | 2 MiB |

Four cores per tile, arranged in a square mesh of 1x1, 2x2, 4x4 or 8x8 tiles. Each core has 64 KiB private scratchpad. Super has 162 MiB writable physical memory; ROM separate. RAM capacities are binary units.

## Subsystems
- HELIX-16: in-order scalar RISC, 32 16-bit GPRs with R0 hardwired zero; 32-bit PC; register pairs for addresses; target four hardware contexts/core, eight 16-bit vector lanes, four signed 48-bit accumulators/context; compact 16-bit and extended 32-bit instruction forms. Scalar baseline defined in architecture; extended features staged.
- NEXUS: deterministic packet mesh with mailboxes, messages, DMA and eventually collectives. No invisible coherent cache. FLOW optional data-ready task scheduling after messaging and threads are stable.
- AXIOM: proposed optional mathematical unit for binary32/64, complex, matrices, FFT, functions; not required for initial compatibility.
- PRISM-16: independent raster, sprite, blit, vector and geometry engines; SPECTRA programmable scanline register lists. 512 sprite descriptors, up to four scrolling layers, 1,024 palette registers, 16 KiB raster program, 64 KiB command FIFO allocation within VRAM. Affine transforms, lines, curves, flat/Gouraud triangles, textures, 16-bit depth; advanced modes staged. Dedicated 16 MiB VRAM.
- HARMONIC-8: eight independent wavetable voices; signed 16-bit samples, 256 samples/table, 2 MiB wave RAM, 32-bit phase, envelope, panning, interpolation; target table morphing, modulation and resonant filter. Stereo signed 16-bit at 48 kHz; higher precision mix. MIDI and optional audio input. No mandatory reverb or effects.
- RELAY-32: four virtual expansion slots, versioned enumerated device capabilities; no undocumented host I/O.
- System controller: boot, interrupts, timer, DMA, deterministic arbitration, storage and I/O.

## Native display
| Mode | Pixels | Formats | Refresh target |
|---|---|---|---|
| Arcade | 320x240 | INDEX8, RGB565 | 60 Hz |
| Multimedia | 640x480 | INDEX8, RGB565 | 60 Hz |
| Studio | 800x600 | INDEX8, RGB565 | 60 Hz |
| Workstation (default) | 1024x768 | INDEX8, RGB565 | 60 Hz |
| Observatory | 1280x1024 | INDEX8, RGB565 | 60 Hz |

INDEX8 uses a selected 256-entry palette bank. RGB565 native direct colour. RGB888 optional specialist still-image format later. Native scanout, not VGA register or BIOS compatibility. Dual independent scanouts share VRAM with explicit allocation, bandwidth and failure. E.g. 1280x1024 RGB565 double buffer + Z16 is 7.5 MiB; 1024x768 RGB565 double buffer is 3 MiB; leaves 5.5 MiB. No promise every mode/texture combination fits.

## Peripheral targets
2 MiB immutable system ROM; 512 MiB virtual fixed disk, up to 2 GiB; 16 MiB removable virtual cartridges. 100 Mbit/s virtual NIC target (not host network entitlement), keyboard, pointer, two analogue joysticks, MIDI, audio capture, optional control surfaces. Disk and external I/O are mediated; no direct host files, network or devices. Nominal 40 MHz virtual master clock; throughput subject to specified device costs and benchmarks, not a claim of real-time host performance.

## GLASS OS
Original small message-passing kernel; isolated processes, typed ports, resource namespaces and timestamped streams. Namespace examples /dev/harmonic/voice/3, /dev/prism/raster, /proc/42/registers. Read/write permissions and driver mediation. Planned journaled filesystem with typed metadata, search and links; media graph, CLI, assembler and live graphical workspace. Distributed namespaces and cluster experiments after a single-machine secure baseline. Guest software is written in FLINT (plus assembly where needed); host emulator preferably built using SIMON when ready. Plan 9-style process namespaces and BeOS-style shared-buffer media are the primary OS influences. See [GLASS OS](GLASS-OS.md), [FLINT](FLINT.md) and [co-design](CODESIGN.md). The goal is diskless interactive native FLINT, kernel and essential services in ROM; full graphical workspace and optional libraries load from disk.

## FLINT
A lean, freestanding, native systems language with direct typed hardware access, explicit memory and deterministic structured parallelism. Five foundations: procedural, data-oriented, functional, modular and concurrent. Interactive top-level code compiles to genuine HELIX-16 instructions in guest RAM. Creative helpers are ordinary libraries, not hidden compiler magic. No compulsory heap, garbage collector, class hierarchy or second scripting language. See FLINT.md.

## Visual identity
Black graphite laboratory workstation, low angular chassis, smoked diagnostic window, compact keyboard, amber/cyan indicators. Observational UI draws on dense scientific instruments: fine grids, cyan and burnt orange, wireframes, graph scales; guest desktop has original compact overlapping windows and pixel icons, not an indistinguishable copy of an existing OS. No fake readings or mandatory retro filter. Three environments: Observatory (host independent of guest), Laboratory (code/debug), Theatre (guest AV output).
