"""Independent least squares check on training folds only. Run from this directory."""
import random
from statistics import mean, pstdev
import xlrd

def split(rows):
    order = list(range(len(rows)))
    random.Random(42).shuffle(order)
    return order[len(order)//5 + bool(len(order)%5):]

def fit(rows):
    # Solve the normal equations with pivoting for this small full-rank design.
    cols = list(zip(*rows))
    matrix = [[sum(a*b for a,b in zip(x,y)) for y in cols] for x in cols[:-1]]
    for i in range(len(matrix)):
        pivot = max(range(i,len(matrix)),key=lambda k:abs(matrix[k][i]))
        matrix[i],matrix[pivot] = matrix[pivot],matrix[i]
        matrix[i] = [n/matrix[i][i] for n in matrix[i]]
        for j,row in enumerate(matrix):
            if i != j:
                matrix[j] = [x-row[i]*y for x,y in zip(row,matrix[i])]
    return [line[-1] for line in matrix]

if __name__ == '__main__':
    sheet = xlrd.open_workbook('data/Concrete_Data.xls').sheet_by_index(0)
    rows = list(dict.fromkeys((1.,*sheet.row_values(i)) for i in range(1,sheet.nrows)))
    train = [rows[i] for i in split(rows)]
    scores = []
    for k in range(5):
        weights = fit([row for i,row in enumerate(train) if i%5 != k])
        errors = [row[-1]-sum(x*w for x,w in zip(row,weights)) for row in train[k::5]]
        scores.append(mean(e*e for e in errors)**.5)
    print('Raw, unique, training:',sheet.nrows-1,len(rows),len(train))
    print('Linear training CV RMSE (MPa):',scores,mean(scores),pstdev(scores))

