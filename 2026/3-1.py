from itertools import combinations

f = open('1.txt').read().split('\n')
 
tr = []
atr = []
for r in range(len(f)):
    rt = []
    for c in range(len(f[r])):
        if f[r][c] == '#':
            rt.append((r,c))
            atr.append((r,c))
    tr.append(rt)
       
#print(atr)
 
sqc = 0
       
for rt in tr:
  if len(rt) > 0:
    nms = []
    for n in rt:
        nms.append(n[1])
        cb = []
    for combo in combinations(nms, 2):
        cb.append(combo)
    #print(cb)
    print(rt,nms,cb)
    for e in cb:
        e1 = (rt[0][0],e[0])
        e2 = (rt[0][0],e[1])
        #print(e1, e2)
        d = e[1]-e[0]
        #print('d',d)
        if (e1[0]+d,e1[1]) in atr:
            if (e2[0]+d,e2[1]) in atr:
                #print('found',e1, e2,'|', (e1[0]+d,e1[1]),(e2[0]+d,e2[1]))
                sqc += 1
                #print('sqc',e1, e2,d)
print(sqc)
