words = ["c=", "c-", "dz=", "d-", "lj", "nj", "s=", "z="]

s = input()

for w in words:
  s = s.replace(w, "*")

print(len(s))