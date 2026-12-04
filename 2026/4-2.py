f = open('in.txt').read().split('\n')
nf = ''
for i in f:
    nf = nf + i    

nms = []
for bc in [nf]:
    tl = 0
    fd = False
    while not fd:
        tl += 1
        kc = []
        for i in range(tl):
            kc.append('?')
        gd = True
        for i in range(len(bc)):
            if kc[i%tl] != '?':
                if bc[i] != '?':
                    if bc[i] != kc[i%tl]:
                        gd = False
                        break
            else:
                kc[i%tl] = bc[i]
        if gd:
            fd = True
            nms.append(tl)
print(sum(nms))            
