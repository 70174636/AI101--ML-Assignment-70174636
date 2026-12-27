"""Run from repository root. --submission additionally checks saved evidence."""
import ast,json,re,sys
from pathlib import Path
tasks=sorted(Path().glob('[ABC][123]_*'))
assert [p.name[:2] for p in tasks]==[f'{pool}{n}' for pool in 'ABC' for n in range(1,4)]
missing=[]
for folder in tasks:
    task=folder.name[:2]
    [path]=folder.glob('*.ipynb')
    assert (folder/'data/README.md').exists()
    notebook=json.loads(path.read_text(encoding='utf8'))
    assert notebook['nbformat']==4
    cells=notebook['cells']
    headings='\n'.join(''.join(c['source']) for c in cells if c['cell_type']=='markdown')
    assert all('## '+str(i)+'.' in headings for i in range(1,8))
    assert '70174636' in headings
    code=[c for c in cells if c['cell_type']=='code']
    for cell in code:
        source=''.join(cell['source'])
        compile(source,str(path),'exec')
        assert 'C:/Users/' not in source and '/content/' not in source
        assert not any(o['output_type']=='error' for o in cell['outputs'])
    executed=sum(c['execution_count'] is not None for c in code)
    print(task,len(code),'compiled,',executed,'executed')
    if executed!=len(code) or not any(c['outputs'] for c in code):
        missing.append(task+' saved run')
    if not list((folder/'figures').glob('*.png')):
        missing.append(task+' figures')
    if not (folder/'report'/f'70174636_{task}_Report.pdf').exists():
        missing.append(task+' revised PDF')
    if not list((folder/'report/source').glob('*')):
        missing.append(task+' report source')
    text='\n'.join(''.join(c['source']) for c in code)
    if 'def stratified' in text:
        import random
        scope={'random':random}
        function=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name=='stratified')
        exec(compile(ast.Module(body=[function],type_ignores=[]),str(path),'exec'),scope)
        labels=[0]*357+[1]*212 if task=='A1' else [0]*800+[1]*200
        parts=scope['stratified'](labels,.2 if task=='A1' else .15)
        assert sorted(sum(parts,[]))==list(range(len(labels)))
        assert list(map(len,parts))==([455,0,114] if task=='A1' else [700,150,150])
for path in [Path('README.md'),*Path().glob('*/README.md'),*Path().glob('*/data/README.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8-sig')):
        if not link.startswith(('http','#')):
            assert (path.parent/link).exists(),(path,link)
print('Static checks passed. Evidence gaps:',len(missing))
if '--submission' in sys.argv and missing:
    raise SystemExit(', '.join(missing))
