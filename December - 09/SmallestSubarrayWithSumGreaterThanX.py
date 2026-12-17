n, x = map(int, input().split())
arr = list(map(int, input().split()))
left = 0 
right = 0
minimum = []
subsum = 0
while right < len(arr):
    subsum += arr[right]
    while subsum > x:
        minimum.append(right - left + 1)
        subsum -= arr[left]
        left += 1
    right += 1
if len(minimum) == 0:
    print(0)
else:
    print(min(minimum))
