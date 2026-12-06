from collections import deque

f = open('6in.txt').read().split('\n')

ct = []
ndn = {}
cct = {}

def addnode(e):
    if e in ndn.keys():
        ndn[e] += 1
    else:
        ndn[e] = 1

def addcon(s,e):
    if e in cct.keys():
        cct[e].append(s)
    else:
        cct[e] = [s]
    if s in cct.keys():
        cct[s].append(e)
    else:
        cct[s] = [e]               

for i in f:
    cts = i.split('-')
    ends = cts[1].split(',')    
    for e in ends:
        ct.append((cts[0],e))
        ct.append((e,cts[0]))
        addnode(e)
        addnode(cts[0])
        addcon(e,cts[0])
        
print(cct)
print(ct)

cnrs = []

for i in ndn.keys():
    #print(i,ndn[i])
    if ndn[i] == 2:
        cnrs.append(i)
print('corners',cnrs)

expl = deque()

distm = []
sn = []
for i in cnrs:
    expl.append((i,0))
    sn.append(i)
while expl:
    e,dist = expl.popleft()
    print(e,dist)    
    for i in cct[e]:
        if i not in sn:
            distm.append((dist,i))
            sn.append(i)
            expl.append((i,dist+1))
    print('expl',expl)
#distm.sort()
#print(distm)



