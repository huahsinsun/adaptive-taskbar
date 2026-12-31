"""Compile the actual policy block with a C++17 compiler. No Explorer required."""
import os
from pathlib import Path
import subprocess
import tempfile

source = (Path(__file__).resolve().parents[1] / "adaptive-taskbar.wh.cpp").read_text(encoding="utf-8")
policy = source.split("// BEGIN portable policy")[1].split("// END portable policy")[0]
cases = """
static_assert(!WantCompact(false, false, true, true)); // normal or desktop
static_assert(WantCompact(true, false, true, true));   // maximized
static_assert(WantCompact(false, true, true, true));   // left or right snap
static_assert(!WantCompact(false, true, true, false)); // snap opt-out
static_assert(!WantCompact(true, true, false, true));  // maximize takes precedence
static_assert(WantCompact(true, false, true, false));
static_assert(BoundProfile(47,27,44).icon == 27);
static_assert(BoundProfile(32,18,32).width == 32);
static_assert(BoundProfile(-1,90,0).height == 28);
static_assert(BoundProfile(-1,90,0).icon == 24);
static_assert(BoundProfile(-1,90,0).width == 26);
static_assert(BoundProfile(999,999,999).width == 160);
"""
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "policy.cpp"
    path.write_text("#include <algorithm>\n" + policy + cases, encoding="utf-8")
    subprocess.run([os.getenv("CXX", "clang++"), "-std=c++17", "-fsyntax-only", str(path)], check=True)
print("Passed", cases.count("static_assert"), "policy checks")
