"""Run the cocotb RTL test without make (e.g. on Windows with Icarus on PATH).

    python test/run_local.py

CI uses test/Makefile instead; both run the same test/test.py against test/tb.v.
"""
from pathlib import Path

from cocotb_tools.runner import get_runner

TEST_DIR = Path(__file__).resolve().parent
SRC_DIR = TEST_DIR.parent / "src"
PROJECT_SOURCES = ["project.v"]  # keep in sync with info.yaml and test/Makefile


def main():
    runner = get_runner("icarus")
    runner.build(
        sources=[SRC_DIR / f for f in PROJECT_SOURCES] + [TEST_DIR / "tb.v"],
        hdl_toplevel="tb",
        includes=[SRC_DIR],
        build_dir=TEST_DIR / "sim_build" / "rtl",
        always=True,
    )
    runner.test(
        hdl_toplevel="tb",
        test_module="test",
        test_dir=TEST_DIR,
        build_dir=TEST_DIR / "sim_build" / "rtl",
    )


if __name__ == "__main__":
    main()
