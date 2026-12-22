N, B = input().split()
B = int(B)

result = 0
for c in N:
  if c.isdigit():
    d = int(c)
  else:
    d = ord(c) - ord("A") + 10
  result = result * B +d

print(result)