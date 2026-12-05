f = open('5in.txt').read().split(' ')

kys = []
for i in f:
    ni = i.replace(']','').replace('[','')
    kys.append(ni)

disp = 0
nms = set()
cb = []
for i in range(len(kys)):
    ncb = []
    ncb.append(i)
    print(ncb)
    cb.append(ncb)
    for j in range(len(kys)):
        nncb = ncb[::]        
        nncb.append(j)
        cb.append(nncb)
        for j in range(len(kys)):
            nnncb = nncb[::]        
            nnncb.append(j)
            cb.append(nnncb)

print(cb)

tly = 0

for seq in cb:
    disp = 0
    for sq in seq:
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
    nms.add(disp)
for i in nms:
    tly += i
print(tly)
