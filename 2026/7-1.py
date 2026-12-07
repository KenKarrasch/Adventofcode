f = open('in.txt').read().split('\n')


for i in f:
    print(i)
 
loc = {}
 
while 'SHOVEL' not in loc.keys():
    for r in f:
        if ' is at' in r:
            sp = r.split(' is at ')
            dest = sp[0]
            nr,nc = [int(i) for i in sp[1].split(',')]
            loc[dest] = (nr,nc)
        print(r)
        if (' is ' in r) and (' from ' in r):
            sp = r.split(' is ')
            dest = sp[0]
            cpl = sp[1].split(' from ')
            fromp = cpl[1]
            if fromp in loc.keys():
                #print(cpl)
                nr,nc = [int(i) for i in cpl[0].split(',')]
                loc[dest] = (loc[fromp][0]+nr,loc[fromp][1]+nc)
        if ' is between ' in r:
            sp = r.split(' is between ')
            dest = sp[0]
            fromp1 = sp[1].split(' and ')[0]
            fromp2 = sp[1].split(' and ')[1]
            if fromp1 in loc.keys() and fromp2 in loc.keys():
                nr = int((loc[fromp1][0] + loc[fromp2][0])/2)
                nc = int((loc[fromp1][1] + loc[fromp2][1])/2)
                loc[dest] = (nr,nc)
  

print(loc['SHOVEL'])
