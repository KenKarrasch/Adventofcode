f = open('10test.txt').read().split('\n\n')

dr = [(-1, 0), (1, 0), (0, -1), (0, 1)]
ttly = 1
for g in f:
    #gd = []
    st = []
    end = []
    pth = []
    rw = 0
    tly = 0
    for r in g.split('\n'):
        #print(r)
        #ln = []
        for c in range(len(r)):
            #print(c)
            #ln.append(r[c])
            if r[c] == '@':
                st.append((rw, c))
            if r[c] == 'S':
                end.append((rw, c))
            if r[c] == '.':
                pth.append((rw, c))
        #gd.append(ln[:])
        rw += 1
    print('Grid has', len(st), 'starting points and', len(end), 'end points with', len(pth), 'path points')
    for rob in st:
        print('Searching for path from', rob)
        expl = [[rob,0]]
        while len(expl) > 0:
            cur, dist = expl.pop(0)
            for d in dr:
                nxt = (cur[0] + d[0], cur[1] + d[1])
                if nxt in pth:
                    pth.remove(nxt)
                    expl.append([nxt, dist + 1])
                if nxt in end:
                    print('Found path from', rob, 'to', nxt, 'with distance', dist + 1)    
                    tly += dist + 1
    ttly *= tly
print('Total distance of all paths found is', ttly)
        
    



