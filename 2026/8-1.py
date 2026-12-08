f = open('in.txt').read().split('\n')

sd = f[0].split(': ')[1]
ln = int(f[1].split(': ')[1])
pl = int(f[2].split(': ')[1])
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
print('ans', sd[ln-1:ln+pl-1])
