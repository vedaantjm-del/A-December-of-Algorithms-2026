
n, t, d = map(int, input().split())
arr = list(map(int, input().split()))

seen = {}

for j in range(d, n):
    i = j - d

    if arr[i] not in seen:
        seen[arr[i]] = i

    req = t - arr[j]

    if req in seen:
        print(seen[req], j)
        break
else:
    print(-1, -1)
