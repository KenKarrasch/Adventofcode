f = open('in.txt').read().split('\n')

sd = f[0].split(': ')[1]
ln = int(f[1].split(': ')[1])
pl = int(f[2].split(': ')[1])
ssd = sd
chk = 1
rf = 0

while len(sd) < ln + pl:
    nc = ''
    for j in range(chk):
        nc = nc + sd[rf+j]
    ncr = ''
    for r in range(len(nc)):
        ncr = nc[r] + ncr
    sd = sd + ncr
    rf += 1
    chk += 1
    if len(sd) > ln + pl:
        break
#print('ans', sd[ln-1:ln+pl-1])

ans = ''
for letter in range(pl):
    print('letter',letter)
    st = len(ssd)
    ln = 100000000000000 + ln
    
    chk = 1
    ost = -1
    orst = 0
    orend = 1
    
    while st < ln: 
        ost = st
        end = st + chk
        orst += 1 
        orend += 2
        st = end
        chk += 1
    st = ost
    print()
    orst -= 1 
    orend -= 2
    chk -= 1
    foc = ln - 1 + letter 
    while True:
        if foc >= end:
            delta = foc - end 
            print('delta',delta)
            foc = 1 + orend - delta
        end = st
        chk -= 1
        st = end - chk
        orst -= 1 
        orend -= 2
        if foc < len(ssd):
            print(ssd[foc])
            ans = ans + ssd[foc]
            break
print(ans)    
