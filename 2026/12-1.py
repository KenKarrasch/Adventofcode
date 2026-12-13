f = open('12in.txt').read().split('\n\n\n')
import math

ep = {}
sz = len(f[0].split('\n')[2])//2
#print(sz)
ep['N'] = (0,sz)
ep['E'] = (sz,2*sz)
ep['S'] = (2*sz,sz)
ep['W'] = (sz,0)

dr = [(0,1),(1,0),(0,-1),(-1,0)]
drnews = {} 
drnews[(0,1)] = 'E'
drnews[(1,0)] = 'S'
drnews[(0,-1)] = 'W'
drnews[(-1,0)] = 'N'

entexit = {} # exiting one cell entering another
entexit['W'] = 'E'
entexit['N'] = 'S'
entexit['E'] = 'W'
entexit['S'] = 'N'

gr = {}
gds = []

for i in f:    
    ltr = i[6]
    mdm = i.split('\n\n')[2].split('\n')
    for st in ['N','E','S','W']:
        for end in ['N','E','S','W']:  
            if st != end:                        
                expl = [(ep[st],0)]      
                sn = []      
                while expl:
                    p, dist = expl.pop()
                    if p == ep[end]:
                        gr[(ltr,st,end)] = dist + 1
                        break
                    for d in dr:                    
                        np = (p[0]+d[0],p[1]+d[1])
                        if np not in sn:
                            sn.append(np)
                            if 0 <= np[0] < len(mdm[0]) and 0 <= np[1] < len(mdm):
                                if mdm[np[0]][np[1]] == '.':
                                    expl.append((np, dist + 1))
                if (ltr,st,end) not in gr.keys():                    
                    gr[(ltr,st,end)] = 100000000000000000000000000000000
gds.append(gr)

def grhmin(gmap,gltr,dpth):
    print(gmap)        
    
    #print('doing',gltr)
    for st in ['N','E','W','S']:# ['N','E','S','W']:
        for end in ['N','E','W','S']: #['N','E','S','W']:  
            best = [100000000000000000000000000000000]             
            if st != end:     
                #print(st,end)     
                sn = {} 
                expl = [(0,ep[st],st,[])]  # expl (distance travelled so far, start coordinates, entrance position 'N', 'E' etc)                        
                while expl:       
                    dist, p, ent, pth = expl.pop() 
                    ltr = gmap[p[0]][p[1]] # current letter
                    if p == ep[end]: # Found the end we were looking for    
                        exitdir = end
                        if gds[dpth][(ltr, ent, end)] < 100000000000000000000000000000000:
                            best.append(dist + gds[dpth][(ltr, ent, end)])
                            print('Path: ',pth,p,gds[dpth][(ltr, ent, end)])
                        break
                    for d in dr:   
                        if drnews[d] != ent: # not exiting in the same direction as coming in for this cell
                            np = (p[0]+d[0],p[1]+d[1])
                            exitdir = drnews[d]  # The exiting direction from this cell                                                            
                            if (np,exitdir) not in sn.keys():
                                sn[(np,exitdir)] = 100000000000000000000000000000000
                            if dist + gds[dpth][(ltr, ent, exitdir)] < sn[(np,exitdir)]:
                                delta = gds[dpth][(ltr, ent, exitdir)]
                                sn[(np,exitdir)] = dist + delta
                                if 0 <= np[0] < len(gmap[0]) and 0 <= np[1] < len(gmap):  
                                    npth = pth[:] + [(np,dist,delta)]      
                                    #print('adding',dpth,dist,gds[dpth][(ltr, ent, exitdir)]+1,dpth)            
                                    expl.append((dist + gds[dpth][(ltr, ent, exitdir)], np, entexit[exitdir], npth))         
            #print(gltr,st,end,best)
            gr[(gltr,st,end)] = min(best)
    #print('gr',gr)
    return(gr)

for recur in range(9):
    print('Recursion',recur)
    gr = {}
    for room in range(len(f)):       
        ltr = f[room][6]
        print('Room',ltr)
        rcm = f[room].split('\n\n')[1].split('\n')  
        grhmin(rcm,ltr,recur)              
    gds.append(gr)
    #print(len(gds))
    #print(gds[-1])
    
   
print(gds[-1][('T','E','W')]-1)


    #for g in gds[recur].keys():
        #print('gds',g,recur+1,gds[recur+1][g])


thumb = {}
thumbm = {}
rcm = ''

# setup mundane and recursice thumb prints
for recur in range(1):    
    for room in range(len(f)):       
        ltr = f[room][6]
        #print('Room',ltr)
        rcm = f[room].split('\n\n')[1].split('\n')     
        thumb[ltr] = rcm

for recur in range(1):    
    for room in range(len(f)):       
        ltr = f[room][6]
        #print('Room',ltr)
        rcm = f[room].split('\n\n')[2].split('\n')     
        thumbm[ltr] = rcm

# print 25 x 25 of letter
for r in range(5):
    rw = thumb['2'][r]
    for nl in range(5):
        ln = ''
        for c in range(5):
            ln = ln + thumbm[rw[c]][nl]
        #print(ln)
    
