seq = open('2-1.txt').read()

f = "roygbv"

rf = 0
frf = 1

lc = 0

while True:
    i = f[frf%len(f)]
    frf += 1
    lc += 1
    if i == seq[rf]:
        rf += 1
    if rf >= len(seq):
        print(lc)
        break
