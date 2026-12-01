nums = {}
for line in open("input"):
    n = int(line)
    if not n in nums:
        nums[n] = 0
    nums[n] += 1

top = sorted(nums.items(), key=lambda kv: kv[1], reverse=True)[:3]
print(top[0][0] * top[1][0] * top[2][0])