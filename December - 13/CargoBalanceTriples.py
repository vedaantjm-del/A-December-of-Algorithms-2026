n = int(input())
nums = list(map(int,input().split()))
nums.sort()
count = 0
for i in range(0, n - 2):
    if i > 0 and nums[i] == nums[i - 1]:
        continue
    fixed = nums[i]
    left = i + 1
    right = n - 1
    while left < right:
        total = fixed + nums[left] + nums[right]

        if total > 0:
            right -= 1
        elif total < 0:
            left += 1
        else:
            count += 1
            left += 1
            right -= 1
            while left < right and nums[left] == nums[left - 1]:
                left += 1
            while left < right and nums[right] == nums[right + 1]:
                right -= 1
print(count)
