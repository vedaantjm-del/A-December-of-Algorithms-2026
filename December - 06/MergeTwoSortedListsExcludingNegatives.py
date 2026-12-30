n, m = map(int, input().split())
l1 = list(map(int, input().split())) if n > 0 else []
l2 = list(map(int, input().split())) if m > 0 else []
n_l1 = [x for x in l1 if x >= 0]
n_l2 = [x for x in l2 if x >= 0]
comb = n_l1 + n_l2
comb.sort()
if comb:
    print(*comb)
else:
    print("[]")
