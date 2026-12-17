n, m = map(int, input().split())
l1 = list(map(int, input().split()))
l2 = list(map(int, input().split()))
n_l1 = [x for x in l1 if x >= 0]
n_l2 = [y for y in l2 if y >= 0]
comb = n_l1.copy()
comb.extend(n_l2)
comb.sort()
for j in comb:
    print(j , end = " ")
