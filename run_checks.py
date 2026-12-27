"""Capture real diagnostic outputs atomically, separate from final notebook results."""
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
commands={'A1':'check_logistic.py','A2':'check_linear.py','B3':'check_nb.py'}
for task in sys.argv[1:] or ['A1','A2','A3','B1','B2','B3']:
    if task not in ('A1','A2','A3','B1','B2','B3'):
        raise ValueError(task)
    folder=next(root.glob(task+'_*'))
    script=commands.get(task)
    args=[script] if script else ['check_samples.py',task]
    output=subprocess.check_output([sys.executable,*args],cwd=folder if script else root,text=True)
    print(task,output,end='')
    (folder/'development.txt').write_text(
        'Independent diagnostic only. See README.md at the repository root for scope.\n'+output,
        encoding='utf8')

