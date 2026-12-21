word = input()
word = word.upper()

alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
counts = [word.count(c) for c in alpha]

m = max(counts)

if counts.count(m) > 1:
  print("?")
else:
  print(alpha[counts.index(m)])