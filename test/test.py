# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0
#
# Tests for the 8-bit counter flow check. The same file runs against the RTL
# (test workflow) and against the gate-level netlist (gl_test job in gds).
#
# Inputs are driven and outputs sampled on the FALLING edge of clk, half a
# period away from the rising edge where the flops update, so there is never
# a race between the testbench and the design.

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge

CLK_PERIOD_NS = 16.666  # ~60 MHz demo board clock (must be an even number of 1 ps steps)


async def reset(dut):
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1


async def cycles(dut, n):
    """Wait n rising edges, then return at the following falling edge."""
    for _ in range(n):
        await FallingEdge(dut.clk)


def count(dut):
    return int(dut.uo_out.value)


@cocotb.test()
async def test_counter(dut):
    cocotb.start_soon(Clock(dut.clk, CLK_PERIOD_NS, unit="ns").start())

    dut._log.info("Reset clears the count")
    await reset(dut)
    assert count(dut) == 0
    assert int(dut.uio_oe.value) == 0, "bidirectional pins must stay inputs"
    assert int(dut.uio_out.value) == 0

    dut._log.info("Enable low: count holds at 0")
    await cycles(dut, 10)
    assert count(dut) == 0

    dut._log.info("Enable high: one increment per clock")
    dut.ui_in.value = 0b0000_0001
    for expected in range(1, 21):
        await cycles(dut, 1)
        assert count(dut) == expected, f"expected {expected}, got {count(dut)}"

    dut._log.info("Only ui_in[0] enables; other inputs are ignored")
    dut.ui_in.value = 0b1111_1110
    dut.uio_in.value = 0xFF
    await cycles(dut, 7)
    assert count(dut) == 20

    dut._log.info("Wraps from 255 to 0")
    dut.ui_in.value = 1
    await cycles(dut, 255 - 20)
    assert count(dut) == 255
    await cycles(dut, 1)
    assert count(dut) == 0

    dut._log.info("Reset in the middle of a count")
    await cycles(dut, 42)
    assert count(dut) == 42
    dut.rst_n.value = 0
    await cycles(dut, 1)
    assert count(dut) == 0
    dut.rst_n.value = 1
    await cycles(dut, 3)
    assert count(dut) == 3
