"""Supplementary text-only multinomial naive Bayes validation check."""
import csv,re,math,random
from collections import Counter
def stratified(labels,fraction):
    groups={}
    for i,label in enumerate(labels):
        groups.setdefault(label,[]).append(i)
    rng=random.Random(42)
    train,valid,test=[],[],[]
    for indices in groups.values():
        rng.shuffle(indices)
        n=round(len(indices)*fraction)
        test.extend(indices[:n])
        if fraction==.15:
            valid.extend(indices[n:2*n])
            n*=2
        train.extend(indices[n:])
    for part in (train,valid,test):
        rng.shuffle(part)
    return train,valid,test
reviews={}
with open('data/Womens Clothing E-Commerce Reviews.csv',encoding='utf8') as file:
    for row in csv.DictReader(file):
        if row['Review Text'].strip():
            text=re.sub(r'<[^>]+>|[^\w]+',' ',(row['Title']+' '+row['Review Text']).lower()).strip()
            if text:
                reviews.setdefault(text,int(row['Rating']))
x=list(reviews)
y=list(reviews.values())
train,valid,test=stratified(y,.15)
classes=range(1,6)
counts={k:Counter() for k in classes}
for i in train:
    counts[y[i]].update(x[i].split())
vocab=set().union(*counts.values())
total={k:sum(counts[k].values())+len(vocab) for k in classes}
prior=Counter(y[i] for i in train)
cm=Counter()
for i in valid:
    words=[w for w in x[i].split() if w in vocab]
    pred=max(classes,key=lambda k: math.log(prior[k])+sum(math.log((counts[k][w]+1)/total[k]) for w in words))
    cm[y[i],pred]+=1
print('Clean, train, validation, held out',len(y),len(train),len(valid),len(test))
print('Validation macro F1',sum(2*cm[k,k]/sum(cm[k,j]+cm[j,k] for j in classes) for k in classes)/5)
print('Validation accuracy',sum(cm[k,k] for k in classes)/len(valid))
