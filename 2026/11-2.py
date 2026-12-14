f = open('11.txt').read().split('\n')

ranges = [[2025.5,2026.5]]

def doarithm(r,condition):  
    np = []
    if ' - ' in condition:           
        co = int(condition.split(' - ')[0])        
        if ' - ' in condition:
            return ((-r[0] + co, -r[1] + co))
    if ' + ' in condition:           
        co = int(condition.split(' + ')[1])        
        if ' + ' in condition:            
            return ((r[0] - co, r[1] - co))   

def addnr(rg):
    if rg[0] < rg[1]:
        return rg
    else: return(rg[1],rg[0])
    

def docalc(inst,ranges):        
    nr = []
    #print('ranges',ranges)
    #print(inst)
    insta = inst.split(' if ')[0].split(' = ')[1]
    for ri in ranges:    
        ar = addnr(doarithm([ri[0],ri[1]],insta)) # Arithmetic origin
        nonr = ri # Non arithmetic origin
        #print('ar',ar,' | nonr',nonr)
        dn = False
        if ' < ' in inst:
            co = int(inst.split(' < ')[1])    

            # got here by failing if test, so numbers must be equasl or above condition number
            if nonr[0] < co < nonr[1]:
                #print('nonr[0] < co < nonr[1]')
                nr.append(addnr((co-0.5,nonr[1])))
            #if nonr[0] > co and nonr[1] > co:  # Both larger than condition
            if nonr[0] > co and nonr[1] > co:  # Both larger than condition
                #print('nonr[0] > co and nonr[1] > co')
                nr.append(addnr(nonr))

            # got here by passing if test, however, they still need to be above or equal
            if ar[0] < co < ar[1]:
                #print('ar[0] < co < ar[1]')
                nr.append(addnr((co-0.5,nonr[1])))#(ar[1], co-0.5))
            if ar[0] < co and ar[1] < co:
                #print('ar[0] < co and ar[1] < co')
                nr.append(ar)                               
            dn = True

        if ' > ' in inst:
            co = int(inst.split(' > ')[1])            
            
            # got here by failing if test            
            if nonr[0] < co+1 < nonr[1]:
                #print('nonr[0] < co < nonr[1]')
                nr.append(addnr((nonr[0],co+0.5)))
                #print(nr)
            if nonr[0] < co+1 and nonr[1] < co+1:
                #print('nonr[0] < co and nonr[1] < co')
                nr.append(addnr(nonr))

            # got here by passing if test
            if ar[0] < co+1 < ar[1]:
                #print('ar[0] < co < ar[1]')
                nr.append((co+0.5,ar[1]))
            if ar[0] > co+1 and ar[1] > co+1:
                #print('ar[0] > co and ar[1] > co')
                nr.append(ar)        
            dn = True

        if not dn:                        
            insta = inst.split(' = ')[1]
            nr.append(ar)
            #print('nr',nr)    
        #print(nr)   
    #print('returning',nr)
    return(nr)

def consolidate_ranges(ranges):
    merged = []

    for start, end in sorted(ranges):
        if merged and start <= merged[-1][1]:
            previous_start, previous_end = merged[-1]
            merged[-1] = (previous_start, max(previous_end, end))
        else:
            merged.append((start, end))

    return merged

bk = []


    
for inst in f[::-1]:
    #print('inst',inst)
    print(inst,len(ranges))
    ranges = docalc(inst,ranges)    
    ranges = consolidate_ranges(ranges)
    print(ranges)
    #print()

tly = 0

for i in ranges:
    tly += i[1]-i[0]

print(tly)
