m, n = map(int, input().split())
order = list(map(int, input().split()))
frnds = list(map(int, input().split()))
for i in order:
    if i in frnds:
        print(i, end = " ")
