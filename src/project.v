/*
 * Copyright (c) 2026 Ishan
 * SPDX-License-Identifier: Apache-2.0
 *
 * Tiny Tapeout flow check: 8-bit counter.
 * Counts up on every rising clk edge while ui_in[0] is high; wraps 255 -> 0.
 * Synchronous active-low reset (rst_n). Flops are not zero at power-up,
 * so the count is undefined until rst_n has been low for at least one clock.
 */

`default_nettype none

module tt_um_ishanjoshi27_counter (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  reg [7:0] count;

  always @(posedge clk) begin
    if (!rst_n)
      count <= 8'd0;
    else if (ui_in[0])
      count <= count + 8'd1;
  end

  assign uo_out  = count;

  // Bidirectional pins unused: drive 0 and keep them as inputs.
  assign uio_out = 8'b0;
  assign uio_oe  = 8'b0;

  // List all unused inputs to prevent lint warnings
  wire _unused = &{ena, ui_in[7:1], uio_in, 1'b0};

endmodule
