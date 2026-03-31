import math

R = [
(21, 6, 1), (16, 6, 0), (15, 1, 0),
(22, 6, 5), (17, 0, 5), (13, 0, 3),
(27, 2, 0), (19, 3, 2), (24, 3, 4),
(29, 5, 4)
]

print("Алгоритм Краскала:")
Rs = sorted(R, key=lambda x: x[0])
U = set()
D = {}
T = []
summa = 0

for r in Rs:
    if r[1] not in U or r[2] not in U:
        '''if r[1] not in U and r[2] not in U:
            D[r[1]] = [r[1], r[2]]
            D[r[2]] = D[r[1]]
        else:
            if not D.get(r[1]):
                D[r[2]].append(r[1])
                D[r[1]] = D[r[2]]
            else:
                D[r[1]].append(r[2])
                D[r[2]] = D[r[1]]'''

        T.append(r)
        U.add(r[1])
        U.add(r[2])
'''
for r in Rs:
    if r[2] not in D[r[1]]:
        T.append(r)
        gr1 = D[r[1]]
        D[r[1]] += D[r[2]]
        D[r[2]] += gr1
'''
for i in T:
    summa += i[0]
print(f"Результат: {T}")
print(f"Суммарный вес MST: {summa}")

print("\nАлгоритм Прима:")
def get_min(R, U):
    rm = (math.inf, -1, -1)
    for v in U:
        rr = min(R, key=lambda x: x[0] if (x[1] == v or x[2] == v) and (x[1] not in U or x[2] not in U) else math.inf)
        if rm[0] > rr[0]:
            rm = rr
    return rm

R_prim = [(math.inf, -1, -1), 
(21, 6, 1), (16, 6, 0), (15, 1, 0),
(22, 6, 5), (17, 0, 5), (13, 0, 3),
(27, 2, 0), (19, 3, 2), (24, 3, 4),
(29, 5, 4)
]

N = 7
U = {1}
T = []
summa = 0

while len(U) < N:
    r = get_min(R_prim, U)
    if r[0] == math.inf:
        break

    T.append(r)
    U.add(r[1])
    U.add(r[2])

for i in T:
    summa += i[0]
print(f"Результат: {T}")
print(f"Суммарный вес MST: {summa}")
