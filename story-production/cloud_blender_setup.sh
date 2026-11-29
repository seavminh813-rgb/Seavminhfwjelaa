#!/usr/bin/env bash
# Rebuild headless Blender for the town-story-engine in a fresh Claude cloud container.
# bpy 5.3 (PyPI) + Mesa EGL so EEVEE renders on CPU, a `blender` command, engine deps and the Kokoro voice.
set -euo pipefail
ENV="${BPY_ENV:-$HOME/.bpyenv}"
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq libegl1 libgl1-mesa-dri libegl-mesa0 libxkbcommon0 \
  libsm6 libxi6 libxxf86vm1 libxfixes3 libxrender1 >/dev/null
[ -x "$ENV/bin/python" ] || uv venv -q -p 3.13 "$ENV"
uv pip install -q -p "$ENV/bin/python" bpy==5.3.0
cat > /usr/local/bin/blender <<SHIM
#!$ENV/bin/python
"""Headless 'blender' stand-in for cloud sessions: runs -b/--python/-P/--python-expr through the bpy 5.3 module."""
import sys, runpy
argv = sys.argv[:]
if "--version" in argv or "-v" in argv:
    import bpy; print("Blender", bpy.app.version_string); sys.exit(0)
own = argv[1:argv.index("--")] if "--" in argv else argv[1:]
jobs = []; i = 0
while i < len(own):
    a = own[i]
    if a in ("--python", "-P"): jobs.append(("file", own[i+1])); i += 2; continue
    if a == "--python-expr": jobs.append(("expr", own[i+1])); i += 2; continue
    if a in ("--python-exit-code",): i += 2; continue
    i += 1
import bpy
if "--factory-startup" in own: bpy.ops.wm.read_factory_settings(use_empty=False)
sys.argv = ["blender"] + argv[1:]
code = 0
try:
    for kind, v in jobs:
        if kind == "file": runpy.run_path(v, run_name="__main__")
        else: exec(compile(v, "<expr>", "exec"), {"__name__": "__main__"})
except SystemExit as e:
    code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
except Exception:
    import traceback; traceback.print_exc(); code = 1
sys.stdout.flush(); sys.exit(code)
SHIM
chmod +x /usr/local/bin/blender
cd "$(dirname "$0")/../skills/town-story-engine"
python3 -m pip install -q -r requirements.txt
python3 setup_check.py --kokoro
echo "Blender ready: $(blender --version)"
