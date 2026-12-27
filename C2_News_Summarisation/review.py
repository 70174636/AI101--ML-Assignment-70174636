"""Generate an offline side-by-side review from manual_review.csv, without copying articles into Git."""
from pathlib import Path
import csv
import html
import sys

def build(rows, output):
    assert len(rows)==20
    cards=[]
    for i, row in enumerate(rows,1):
        article=html.escape(row['article'])
        summary=html.escape(row['summary'])
        cards.append(f"""<section id="row{i}"><header>Article {i} of 20</header><div class="grid">
        <article>{article}</article><aside><h2>T5 summary</h2><p>{summary}</p>
        <label for="s{i}">Does the summary contain an unsupported claim?</label>
        <select id="s{i}"><option value="">Unchecked</option><option>Yes</option><option>No</option><option>Unclear</option></select>
        <label for="n{i}">Evidence or correction</label><textarea rows="6" id="n{i}"></textarea></aside></div></section>""")
    output.write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>XSum factual review</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;max-width:1060px;padding:24px;background:#f5f7fa;color:#193247;font:16px/1.6 system-ui}
section{background:white;border:1px solid #d5dfe9;padding:20px;margin:20px 0;border-radius:12px}
.grid{display:grid;gap:2em;grid-template-columns:1.5fr 1fr}header,h2{font-size:1.15em;color:#145962;font-weight:bold;margin:0 0 12px}
article{white-space:pre-line}aside{align-self:start;position:sticky;top:6em}
nav{background:#113752;color:white;position:sticky;top:0;z-index:1;display:flex;justify-content:space-between;align-items:center;padding:12px;border-radius:10px}
button,textarea,select{font:inherit;border-radius:6px;border:1px solid #8babbf;padding:8px}
textarea,select{width:100%;margin:6px 0 16px}button{background:#d2fae9;cursor:pointer}
@media(max-width:750px){.grid{display:flex;flex-direction:column-reverse}aside{position:static}}
</style><h1>C2 · XSum factual review</h1>
<p>Fiza Nadeem · 70174636 · Section C</p>
<p>Check every person, event, place, date and number against the full article. Mark Yes if even one claim lacks support. Count an omission only when it changes a claim. Export your notes before closing.</p>
<nav><span id="count"></span><button id="save">Export review</button></nav>
""" + '\n'.join(cards)+"""
<script>
const all = Array.from(document.querySelectorAll('section'));
function results(){return all.map((s,i)=>({article:i+1,unsupported:s.querySelector('select').value,evidence:s.querySelector('textarea').value}))}
function refresh(){const r=results(); document.getElementById('count').textContent=r.filter(x=>x.unsupported).length+'/20 reviewed · '+r.filter(x=>x.unsupported==='Yes').length+' unsupported · '+r.filter(x=>x.unsupported==='Unclear').length+' unclear'}
document.addEventListener('change',refresh);refresh();
document.getElementById('save').onclick=()=>{const link=document.createElement('a');link.href=URL.createObjectURL(new Blob([JSON.stringify(results(),null,2)],{type:'application/json'}));link.download='70174636_C2_review.json';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000)};
</script></html>""",encoding='utf8')

if __name__=='__main__':
    path=Path(sys.argv[1] if len(sys.argv)>1 else 'manual_review.csv')
    with path.open(encoding='utf8',newline='') as f:
        build(list(csv.DictReader(f)),path.with_suffix('.html'))
