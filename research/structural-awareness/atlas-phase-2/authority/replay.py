"""Reproduce the canonical A22 and task-sufficiency suites without changing sources."""
import subprocess,sys,json
from pathlib import Path
base=Path(__file__).resolve().parents[3]/'ecosystem-awareness'
gate=base/'gate-diagnostic'
for folder,filename in [(base/'baseline/fixtures/00K-FORMAL/full-cube','test_full_cube.py'),(gate,'test_interface_task_sufficiency.py')]:
    subprocess.run([sys.executable,'-B','-m','unittest','-q',filename],cwd=folder,check=True)
results=json.loads(subprocess.check_output([sys.executable,'-B','interface_task_sufficiency.py'],cwd=gate))
assert results==json.loads(Path(__file__).with_name('a22-results.json').read_text())
print('Nine bounded comparisons match the recorded A22 output.')
