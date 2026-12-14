f = open('11test.txt').read().split('\n')

print(f)

acc = [412]

def docalc(inst):    
    condition = ''
    if ' if ' in inst:
        condition = inst.split(' if ')[0].split(' = ')[1]
    else:
        condition = inst.split('=')[1]        
    if ' + ' in condition:
        acc[0] += int(condition.split(' + ')[1])
    if ' - ' in condition:
        acc[0] = int(condition.split(' - ')[0]) - acc[0]


for inst in f:
    dn = False
    if '<' in inst:
        if acc[0] < int(inst.split('<')[1]):
            docalc(inst)
        dn = True
    if '>' in inst:
        if acc[0] > int(inst.split('>')[1]):
            docalc(inst)
        dn = True

    if not dn:
        docalc(inst)
    print(acc[0])

print(acc[0])
            
