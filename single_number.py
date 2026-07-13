nums = list(map(int, input().split()))

ans = 0

for i in range(len(nums)):
    ans =ans^ nums[i]

print(ans)