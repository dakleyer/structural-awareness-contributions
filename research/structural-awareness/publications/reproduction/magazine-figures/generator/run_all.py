import sys, importlib
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
mods = sys.argv[1].split(',')
for m in mods:
    mod = importlib.import_module(m)
    importlib.reload(mod)
keys = sys.argv[2].split(',') if len(sys.argv) > 2 else None
build.run(keys)
