from itertools import permutations

seq = open('2-1.txt').read()

f = 'roygbv'

ltrs = set()
for i in seq:
    if i not in ltrs:
        ltrs.add(i)

lc = {}

for l in ltrs:
    lc[l] = 0

for i in seq:
    lc[i] += 1

chs = []

for i in lc.keys():
    chs.append((lc[i],i))

seqs = ''
for i in ltrs:
    seqs = seqs + i

letters = seqs
all_combos = []
for length in range(1, len(letters) + 1):
  for combo in permutations(letters, length):
      if (len(combo) == len(ltrs)):
        all_combos.append("".join(combo))

best = []
for c in all_combos:
    seq = ''
    for cm in c:
        for _ in range(lc[cm]):

            seq = seq + cm
    rf = 0
    frf = 1
    nlc = 0
    while True:
        i = f[frf%len(f)]
        frf += 1
        nlc += 1
        if i == seq[rf]:
            rf += 1
        if rf >= len(seq):            
            best.append(nlc)
            break

print(max(best))
