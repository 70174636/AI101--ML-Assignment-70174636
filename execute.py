"""Run selected tasks from the repository root using the active Python kernel."""
from pathlib import Path
import argparse
import sys
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parent
folders = {p.name[:2]: p for p in root.glob('[ABC][123]_*')}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('tasks', nargs='+', choices=sorted(folders))
args = parser.parse_args()
failed = []
for task in dict.fromkeys(args.tasks):
    folder = folders[task]
    [path] = folder.glob('*.ipynb')
    print('Running', task, flush=True)
    try:
        notebook = nbformat.read(path, as_version=4)
        for cell in notebook.cells:
            if cell.cell_type == 'code':
                cell.outputs = []
                cell.execution_count = None
        client = NotebookClient(notebook, kernel_name='python3', timeout=None,
                                resources={'metadata': {'path': str(folder)}})
        def save_stage(cell,cell_index,**kwargs):
            print('Executed cell',cell_index,flush=True)
            nbformat.write(notebook,folder/'stage.json')
        client.on_cell_executed=save_stage
        client.execute()
        nbformat.validate(notebook)
        if not (folder / f'{task}-evidence.zip').exists():
            raise RuntimeError('Missing evidence ZIP')
        temp = path.with_suffix('.ipynb.tmp')
        nbformat.write(notebook, temp)
        temp.replace(path)
        print('Saved', path)
    except Exception as error:
        failed.append(task)
        print(task, error, file=sys.stderr)
if failed:
    raise SystemExit('Failed tasks: ' + ', '.join(failed))
