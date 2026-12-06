from collections import deque
from itertools import permutations
from math import isclose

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
    for i in cct[e]:
        if i not in sn:
            sn.append(i)
            expl.append((i,dist+1))
    
expl = deque()


def getcnrdists(st):
    expl.append((st,0))
    sn = []
    dists = [-1,-1,-1,-1]
    while expl:
        e,dist = expl.popleft()
        for i in cct[e]:
            if i not in sn:
                distm.append((dist,i))
                sn.append(i)
                expl.append((i,dist+1))
                if i == '1':
                    dists[0] = dist
                if i == '2':
                    dists[1] = dist
                if i == '3':
                    dists[2] = dist
                if i == '2026':
                    dists[3] = dist

    return(dists)


crndists = []

for i in cnrs:
    crndists.append(getcnrdists(i))

print(crndists)
                        
#[[16, 63, 12, 48], [62, 15, 66, 30], [48, 37, 34, 24], [30, 41, 44, 54]]

def getlastcoord(dsts, lightIdPoints):

    ref = next(iter(lightIdPoints))
    ref_x, ref_y = lightIdPoints[ref]
    ans = []

    def close(a, b):
        return isclose(a, b, rel_tol=0, abs_tol=1e-9)

    for ne, sw, se, nw in permutations(dsts):
        ne_sum = ref_x + ref_y + ne[ref]
        sw_sum = ref_x + ref_y - sw[ref]
        se_diff = ref_x - ref_y + se[ref]
        nw_diff = ref_x - ref_y - nw[ref]

        points = []
        for i in range(len(dsts[0])):
            s = ne_sum - ne[i]
            t = se_diff - se[i]
            x, y = (s + t) / 2, (s - t) / 2

            if not close(s, sw_sum + sw[i]) or not close(t, nw_diff + nw[i]):
                break

            if i in lightIdPoints:
                known_x, known_y = lightIdPoints[i]
                if not close(x, known_x) or not close(y, known_y):
                    break

            points.append((x, y))
        else:
            if not close(ne_sum, se_diff + sw_sum - nw_diff):
                continue

            min_x = min(x for x, y in points)
            max_x = max(x for x, y in points)
            min_y = min(y for x, y in points)
            max_y = max(y for x, y in points)

            lower = max(sw_sum - min_y, nw_diff + max_y)
            upper = min(min_x, se_diff + sw_sum - max_x)

            if lower > upper and not close(lower, upper):
                continue

            point3x, point3y = points[3]
            if not any(
                close(point3x, x) and close(point3y, y)
                for x, y in ans
            ):
                ans.append((point3x, point3y))

    return ans[0]

lightIdPoints = {
    0: (47, 30),
    1: (29, 59),
    2: (56, 35),
}

print(getlastcoord(crndists, lightIdPoints))
