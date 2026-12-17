nums = [int(input()) for _ in range(10)]

s = set()
for i in range(10):
  s.add(nums[i] % 42)

print(len(s))