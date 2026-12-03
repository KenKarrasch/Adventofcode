from itertools import combinations

f = open('1.txt').read().split('\n')
 
tr = []
atr = []
for r in range(len(f)):
    for c in range(len(f[r])):
        if f[r][c] == '#':
            atr.append((r,c))
       
print(len(atr))
#print(atr)
 
sqc = 0
       
for ec1 in range(len(atr)):
    if ec1%10 == 0: print(ec1)
    for ec2 in range(ec1+1, len(atr)):                
        e1 = atr[ec1]
        e2 = atr[ec2]        
        dr = e1[0]-e2[0]
        dc = e1[1]-e2[1]
        if (e1[0]-dc,e1[1]+dr) in atr:
            if (e2[0]-dc,e2[1]+dr) in atr:
                sqc += 1

print(sqc/2)
