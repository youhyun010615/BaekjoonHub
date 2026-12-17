nums = ["ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"]
num = input()
total = 0

for c in num:
  for i in range(len(nums)):
    if c in nums[i]:
      total += i + 3

print(total)