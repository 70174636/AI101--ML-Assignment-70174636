"""Check saved numerical results against the notebook streams and LaTeX tables."""
from pathlib import Path
import csv
import json
import math
import re
import sys

def check(folder):
    task=folder.name[:2]
    notebook=json.loads(next(folder.glob('*.ipynb')).read_text(encoding='utf8'))
    code=[c for c in notebook['cells'] if c['cell_type']=='code']
    counts=[c['execution_count'] for c in code]
    assert counts==list(range(1,len(code)+1)),(task,counts)
    outputs=[o for c in code for o in c['outputs']]
    assert not any(o['output_type']=='error' for o in outputs)
    stream=''.join(''.join(o.get('text',[])) for o in outputs)
    assert 'Saved '+task+'-evidence.zip' in stream
    images=list((folder/'figures').glob('*.png'))
    assert images and all(p.read_bytes().startswith(b'\x89PNG\r\n\x1a\n') for p in images)
    assert sum('image/png' in o.get('data',{}) for o in outputs)>=len(images)
    source=folder/'report/source'
    name='70174636_'+task+'_Report'
    pdf=(source.parent/(name+'.pdf')).read_bytes()
    assert pdf.startswith(b'%PDF') and b'%%EOF' in pdf[-100:]
    tex=(source/(name+'.tex')).read_text(encoding='utf8')
    assert all(word in tex for word in ['IEEEtran','a4paper','10pt','AI Use Disclosure','References','70174636'])
    figures=re.findall(r'includegraphics\[.*?\]\{(.*?)\}',tex)
    assert figures and all((source/f).is_file() for f in figures)
    with (source/'comparison.csv').open(encoding='utf8') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)>1
    columns={'A1':'precision recall F1 AUC','A2':'MAE RMSE R2','A3':'accuracy macro weighted',
             'B1':'precision recall F1 PR ROC','B2':'MAE MSE RMSE R2','B3':'accuracy macro weighted ordinal_MAE',
             'C1':'BLEU chrF','C2':'rouge1 rouge2 rougeL length','C3':'BLEU1 BLEU2 BLEU3 BLEU4 Distinct'}
    if task in columns:
        for row in rows:
            values=[float(row[k]) for k in columns[task].split()]
            assert all(math.isfinite(v) for v in values)
            shown=[f'{v:.3f}' for v in values]
            if task=='C3':
                shown[-1]=row['Distinct']
            assert ' & '.join(shown) in tex,(task,row)
            assert row[''] in stream,(task,row[''])
    print(task,len(code),'executed cells,',len(images),'figures,',len(rows),'comparison rows')

if __name__=='__main__':
    tasks=sys.argv[1:] or [d.name[:2] for d in sorted(Path().glob('[ABC][123]_*'))]
    for task in tasks:
        check(next(Path().glob(task+'_*')))
