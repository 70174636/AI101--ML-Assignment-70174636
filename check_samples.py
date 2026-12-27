"""Small standalone data-path checks. Never use these scores for model selection."""
from pathlib import Path
import csv
import math
import statistics
import random
import re
from collections import Counter,defaultdict

def read(task,filename,n):
    folder=next(Path('.').glob(task+'_*'))/'data'
    path=next(folder.rglob(filename),folder/'development.csv')
    with path.open(encoding='utf-8-sig',newline='') as stream:
        reader=csv.DictReader(stream)
        rows=[next(reader) for _ in range(n)]
    unique={}
    for row in rows:
        key=' '.join(row.get(k,'') for k in ['title','company_profile','description','requirements','benefits'])
        key=re.sub(r'<[^>]+>|[^\w]+',' ',key.lower()).strip()
        if key:
            unique.setdefault(key,row)
    records=list(unique.items())
    rng=random.Random(42)
    if task=='B1':
        groups=defaultdict(list)
        for pair in records:
            groups[pair[1]['fraudulent']].append(pair)
        train,dev=[],[]
        for group in groups.values():
            rng.shuffle(group)
            count=round(.15*len(group))
            train.extend(group[2*count:])
            dev.extend(group[count:2*count])
        return train,dev
    rng.shuffle(records)
    return records[n//5:],records[:n//5]

def jobs():
    train,dev=read('B1','fake_job_postings.csv',17880)
    # A small text-only multinomial NB with equal class priors.
    freq=[Counter(),Counter()]
    for text,row in train:
        freq[int(row['fraudulent'])].update(text.split())
    vocab=set(freq[0])|set(freq[1])
    totals=[sum(c.values())+len(vocab) for c in freq]
    weights={w:math.log((1+freq[1][w])*totals[0]/((1+freq[0][w])*totals[1])) for w in vocab}
    cm=Counter()
    for text,row in dev:
        positive=sum(weights.get(w,0) for w in text.split())>=0
        cm[int(row['fraudulent']),int(positive)]+=1
    print('B1',len(train),len(dev),cm,'fraud F1',2*cm[1,1]/(2*cm[1,1]+cm[1,0]+cm[0,1]))

def wine():
    train,dev=read('B2','winemag-data-130k-v2.csv',15000)
    constant=statistics.mean(int(row['points']) for _,row in train)
    errors=[int(row['points'])-constant for _,row in dev]
    print('B2',len(train),len(dev),'mean',constant,'MAE',statistics.mean(map(abs,errors)),
          'RMSE',statistics.mean(x*x for x in errors)**.5)

def beans():
    folder=next(Path('.').glob('A3_*'))/'data'
    with next(folder.rglob('Dry_Bean_Dataset.arff')).open() as stream:
        rows=list(csv.reader(line for line in stream if line.strip() and not line.startswith(('%','@'))))
    assert len(rows)==13611 and all(len(r)==17 for r in rows)
    groups=defaultdict(list)
    for row in dict.fromkeys(tuple(r) for r in rows):
        groups[row[-1]].append(tuple(map(float,row[:-1])))
    assert len(groups)==7
    rng=random.Random(42)
    train,dev=[],[]
    for label,examples in groups.items():
        rng.shuffle(examples)
        n=round(.15*len(examples))
        train.extend((x,label) for x in examples[2*n:])
        dev.extend((x,label) for x in examples[n:2*n])
    sd=list(map(statistics.pstdev,zip(*(x for x,y in train))))
    centers={label:list(map(statistics.mean,zip(*(x for x,y in train if y==label)))) for label in groups}
    cm=Counter()
    for x,y in dev:
        pred=min(groups,key=lambda k:sum(((a-b)/s)**2 for a,b,s in zip(x,centers[k],sd)))
        cm[y,pred]+=1
    print('A3',len(train),len(dev),'nearest centroid macro F1',
          statistics.mean(2*cm[k,k]/sum(cm[k,j]+cm[j,k] for j in groups) for k in groups))

if __name__=='__main__':
    import sys
    for task in sys.argv[1:]:
        {'A3':beans,'B1':jobs,'B2':wine}[task]()
