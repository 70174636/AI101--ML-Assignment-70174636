"""Training-only five-fold check using standardised logistic gradient descent."""
import random,csv,math,statistics
def stratified(labels,fraction):
    groups={}
    for i,label in enumerate(labels):
        groups.setdefault(label,[]).append(i)
    rng=random.Random(42)
    train,valid,test=[],[],[]
    for label,indices in groups.items():
        rng.shuffle(indices)
        n=math.ceil(len(indices)*fraction) if label==0 else round(len(indices)*fraction)
        test.extend(indices[:n])
        if fraction==.15:
            valid.extend(indices[n:2*n])
            n*=2
        train.extend(indices[n:])
    for part in (train,valid,test):
        rng.shuffle(part)
    return train,valid,test
with open('data/breast_cancer.csv') as file:
    rows=list(csv.reader(file))[1:]
X=[list(map(float,row[:-1])) for row in rows]
y=[1-int(row[-1]) for row in rows]
train,_,test=stratified(y,.2)
assert len(train)==455 and len(test)==114
folds=[[] for i in range(5)]
for label in (0,1):
    for i,j in enumerate(k for k in train if y[k]==label):
        folds[i%5].append(j)
scores=[]
for valid in folds:
    fit=[i for i in train if i not in valid]
    cols=list(zip(*(X[i] for i in fit)))
    mu=list(map(statistics.mean,cols))
    sd=list(map(statistics.pstdev,cols))
    z={i:[1]+[(x-m)/s for x,m,s in zip(X[i],mu,sd)] for i in train}
    w=[0.]*31
    for epoch in range(80):
        for i in fit:
            residual=y[i]-1/(1+math.exp(-sum(v*x for v,x in zip(w,z[i]))))
            w=[v+.003*residual*x for v,x in zip(w,z[i])]
    pos=[i for i in valid if sum(v*x for v,x in zip(w,z[i]))>=0]
    tp=sum(y[i] for i in pos)
    scores.append(2*tp/(len(pos)+sum(y[i] for i in valid)))
print('Training fold malignant F1',scores,statistics.mean(scores),statistics.pstdev(scores))
