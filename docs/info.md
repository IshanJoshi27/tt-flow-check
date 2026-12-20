<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

An 8-bit synchronous up-counter. On each rising edge of `clk`, if `ui_in[0]` (EN) is high, the count
increments by one and wraps from 255 to 0. The count is driven on `uo_out[7:0]`.
`rst_n` is a synchronous active-low reset that clears the count to 0.
The bidirectional pins are unused and are kept as inputs.

This design exists only to check the Tiny Tapeout IHP flow (GDS, precheck, gate-level test, docs)
before the real protocol emulator design goes into this flow.

## How to test

1. Hold `rst_n` low for at least one clock, then release it. `uo_out` reads 0.
2. Set `ui_in[0]` high. `uo_out` increments once per clock.
3. Set `ui_in[0]` low. `uo_out` holds its value.

## External hardware

None. Watch `uo_out` with LEDs or a logic analyzer, using a slow clock.
