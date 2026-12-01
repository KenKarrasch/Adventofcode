f = [int(i) for i in open('in.txt').read().split('\n')]

nf = []
dl = set()

for i in f:
    ct = 0
    for j in f:
        if j == i:
            ct += 1
    if i not in dl:
        nf.append((ct,i))
    dl.add(i)
nf.sort()

print(nf[-1][1]*nf[-2][1]*nf[-3][1])
print(nf[0][1]*nf[1][1]*nf[2][1])
