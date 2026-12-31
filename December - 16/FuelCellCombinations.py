MOD = 10**9 + 7
n, T = map(int, input().split())
capacities = list(map(int, input().split()))
dp_min = [float('inf')] * (T + 1)
ways = [0] * (T + 1)
dp_min[0] = 0
ways[0] = 1
for coin in capacities:
    for amount in range(coin, T + 1):
        ways[amount] = (ways[amount] + ways[amount - coin]) % MOD
        if dp_min[amount - coin] != float('inf'):
            dp_min[amount] = min(
                dp_min[amount],
                dp_min[amount - coin] + 1
            )
if dp_min[T] == float('inf'):
    print(-1, 0)
else:
    print(dp_min[T], ways[T])
