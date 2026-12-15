#!/usr/bin/env python3
"""Re-render every figure (fig-*/make.py or make.sh), then rebuild the inventory.
    python3 tools/build_all.py [fig-id ...]
"""
import glob
import os
import subprocess
import sys

F = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
want = set(sys.argv[1:])
fail = 0
for d in sorted(glob.glob(os.path.join(F, "fig-*"))):
    if want and os.path.basename(d) not in want:
        continue
    for script, cmd in (("make.py", [sys.executable]), ("make.sh", ["bash"])):
        p = os.path.join(d, script)
        if os.path.exists(p):
            r = subprocess.run(cmd + [p], cwd=d)
            fail |= r.returncode != 0
            break
r = subprocess.run([sys.executable, os.path.join(F, "tools", "build_inventory.py")])
sys.exit(fail or r.returncode)
