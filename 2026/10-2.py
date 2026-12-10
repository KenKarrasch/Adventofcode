f = open('10in.txt').read().split('\n\n')

# No solve yet, works for test input, and would work for the real input.  Needs optimisation.
# The only heuristic implemented so far is "for each move, at least one robot should be moving closer to shelter."

from collections import deque

dr = [(-1, 0), (1, 0), (0, -1), (0, 1)]
dstr = {(-1, 0): 'U', (1, 0): 'D', (0, -1): 'L', (0, 1): 'R'}


def prt(n,pth):
    ct = 0    
    fpp = f[n].split('\n')    
    print(pth)
    for p in pth:
        print('Path point:', p)
    npth = []
    for p in pth:
        npth.append(p[0])
        npth.append(p[1])
        npth.append(p[2])
        
    for r in range(len(fpp)):
        ln = ''        
        for c in range(len(fpp[r])):
            #print('Checking', (r,c), 'in', pth)
            if (r,c) in npth:                
                ln = ln + str(ct%10)
                ct += 1            
            else:                
                ln = ln + fpp[r][c]                            
        print(ln)

def getpathsold(robs,pthin,end):

    print('Grid has', len(st), 'starting points and', len(end), 'end points with', len(pthin), 'path points')
    pths = []
    pth = pthin[:]
    print('robs:', robs)
    for robr in range(len(robs)):        
        rob = robs[robr]
        if end[robr] == robs[robr]:
            pths.append([rob])
            continue
        print('Searching for path from', rob)
        expl = [[rob,0,[rob]]]
        while len(expl) > 0:
            cur, dist, path = expl.pop(0)
            for d in dr:
                nxt = (cur[0] + d[0], cur[1] + d[1])
                if nxt in pth:
                    pth.remove(nxt)
                    expl.append([nxt, dist + 1, path[:] + [nxt]])
                if nxt in end:
                    print('gp Found path from', rob, 'to', nxt, 'with distance', dist + 1)
                    print(path + [nxt])
                    pths.append(path + [nxt])
                    break
    outpths = []
    for p in pths:
        np = []
        for n in p:
            np.append(n)
        outpths.append(np)
    return outpths

def getpaths(robs, pthin, end, dr):
    #print(
    #    f"Grid has {len(robs)} starting points and "
    #    f"{len(end)} end points with {len(pthin)} path points"
    #)
    pths = []
    available = set(pthin)
    end_set = set(end)

    for robr, rob in enumerate(robs):
        if robr < len(end) and end[robr] == rob:
            pths.append([rob])
            continue

        #print("Searching for path from", rob)
        visited = {rob}
        expl = deque([(rob, 0, [rob])])
        found = False

        while expl and not found:
            cur, dist, path = expl.popleft()
            for dx, dy in dr:
                nxt = (cur[0] + dx, cur[1] + dy)
                if nxt not in available or nxt in visited:
                    continue

                visited.add(nxt)
                new_path = path + [nxt]

                if nxt in end_set:
                    #print(
                    #    f"gp Found path from {rob} to {nxt} "
                    #    f"with distance {dist + 1}"
                    #)
                    #print(new_path)
                    pths.append(new_path)
                    found = True
                    break

                expl.append((nxt, dist + 1, new_path))

        # Remove cells used by this robot's found path if paths must not overlap
        if found:
            for cell in pths[-1]:
                available.discard(cell)

    return [list(p) for p in pths]



ttly = 1
for g in f:
    st = []
    end = []
    gpth = []
    rw = 0
    tly = 0
    print(g)
    for r in g.split('\n'):
        for c in range(len(r)):
            if r[c] == '@':
                st.append((rw, c))
            if r[c] == 'S':
                end.append((rw, c))
            if r[c] in '.@S':
                gpth.append((rw, c))
        rw += 1
    print('Grid has', len(st), 'starting points and', len(end), 'end points with', len(gpth), 'path points')
    endt = tuple(end)        
    print()
    sn = []
    expl = [[tuple(st),[tuple(st)],[]]]
    while len(expl) > 0:
    #for i in range(5):
        curst, pth, mvfwdd = expl.pop(0)
        if curst in sn:
            continue
        else:
            sn.append(curst)
        
        if curst == endt:                
            tly += len(pth)-1
            print('Found path from', curst, 'to', nxt, 'with distance', len(pth)-1)   
            #for o in mvfwdd:
                #print(o)         
            break
        shortpths = getpaths(curst,gpth,end,dr)
        #print('curst:', curst)
        #for ip in range(len(shortpths)):
            #print('shortpths:',ip, shortpths[ip])
        for d in dr:     
            #print(dstr[d])                   
            nxti = []                
            for robs in curst:
                if (robs[0] + d[0], robs[1] + d[1]) in gpth:                    
                    nxti.append((robs[0] + d[0], robs[1] + d[1]))
                else:                    
                    nxti.append((robs[0], robs[1]))    
            mvfwd = False
            #mvfwd = True
            for nx in range(len(nxti)):                
                if nxti[nx] in shortpths[nx]:
                    #print('Moving forward',nxti[nx], shortpths[nx])
                    mvfwd = True
            if not mvfwd:
                print('Not moving forward')
                #continue
            nxt = tuple(nxti)            
            if nxt not in pth and nxt != curst and mvfwd:
                npth = pth[:] + [nxt]
                if not mvfwd:
                    nmvfwdd = mvfwdd[:] + [curst[:]] + [nxt[:]] + [nxti[:]] + [shortpths[:]]
                else:
                    nmvfwdd = mvfwdd[:]
                expl.append([nxt, npth, nmvfwdd])                    
    ttly *= tly
print('Total distance of all paths found is', ttly)
