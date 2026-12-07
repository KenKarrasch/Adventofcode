from collections import defaultdict
from sympy import Matrix

f = open('7in.txt').read().split('\n')

equations = []
names = set()

for r in f:
    
    coefficients = defaultdict(int)
    if ' is at' in r:
        sp = r.split(' is at ')
        dest = sp[0]
        coefficients[dest] = 1
        x,y = [int(i) for i in sp[1].split(',')]        
    if (' is ' in r) and (' from ' in r):
        sp = r.split(' is ')
        dest = sp[0]
        cpl = sp[1].split(' from ')
        fromp = cpl[1]             
        coefficients[dest] = 1
        coefficients[fromp] -= 1
        x,y = [int(i) for i in cpl[0].split(',')]            
    if ' is between ' in r:
        sp = r.split(' is between ')
        dest = sp[0]
        x,y = 0,0
        fromp1 = sp[1].split(' and ')[0]
        fromp2 = sp[1].split(' and ')[1]
        coefficients[dest] = 2
        coefficients[fromp1] -= 1
        coefficients[fromp2] -= 1


    names.update(coefficients)
    equations.append((coefficients, x, y))

names = sorted(names)
column = {name: i for i, name in enumerate(names)}
n = len(names)

matrix = Matrix([
    [coefficients.get(name, 0) for name in names] + [x, y]
    for coefficients, x, y in equations
])

reduced, pivots = matrix.rref()

pivot_row = {pivot: row for row, pivot in enumerate(pivots)}
free_columns = set(range(n)) - pivot_row.keys()

for name in ("SHOVEL", "X"):
    row = pivot_row.get(column[name])
    print(f"{name} = {reduced[row, n]},{reduced[row, n + 1]}")
