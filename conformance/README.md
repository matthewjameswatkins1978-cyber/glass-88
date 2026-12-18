# Bootstrap conformance

Run from repository root: `python3 -m unittest discover -s conformance -v`.
The independent oracle is intentionally a narrow executable specification (scalar ALU, instruction vectors, phase/sample math), not an emulator or proof of implementation. JSON vectors are usable by any host implementation; future adapter must compare real guest outputs with these expectations. Timing, memory/MMIO, NEXUS, complete voice/rendering pipeline and snapshot tests must be added as defined contracts become executable.

ROM map revision 2 fixture `rom_layout.json` and `test_rom_contract.py` check the revised address span, reset vector, planning budget and documented map for consistency. These are **static contract checks**, not proof of a boot, linked ROM fit, compiler or kernel. A real emulator adapter and actual ROM image are required at the specified milestones.
