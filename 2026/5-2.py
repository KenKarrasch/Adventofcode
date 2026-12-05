f = open('5in.txt').read().split(' ')

kys = []
for i in f:
    ni = i.replace(']','').replace('[','')
    kys.append(ni)

codes = set()

def getdisp(sq,disp):        
    ky = kys[sq]
    if ky.isdecimal():
        disp = 10*disp + int(ky)
    if ky[0] == '*':
        disp = disp * int(ky[1:])
    if ky[0] == '/':
        disp //= int(ky[1:])
    if '->' in ky:
        a,b = ky.split('->')
        disp = int(str(disp).replace(a,b))        
    if ky in 'oct':
        disp = int(oct(disp)[2:])
    if ky in 'bksp':  
        if len(str(disp)) < 2:
            disp = 0     
        else:
            disp = int(str(disp)[0:-1])    
    if disp < 10000:
        return disp
    else:
        return -1

cds = [0]

while len(cds) > 0:
    disp = cds.pop()
    print(disp)
    if disp in codes:
        continue
    else:
        codes.add(disp)
    for b in range(len(kys)):
        ndisp = getdisp(b,disp)
        if ndisp != -1:
            cds.append(ndisp)

print(sum(codes))
            



