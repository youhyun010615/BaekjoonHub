N = int(input())
count = 0

for _ in range(N):
  word = input()    #aba
  seen = []
  ok = True

  for i in range(len(word)):
    if i > 0 and word[i-1] == word[i]:
      continue
    if word[i] in seen:
      ok = False
      break
    seen.append(word[i])

  if ok:
    count+=1

print(count)