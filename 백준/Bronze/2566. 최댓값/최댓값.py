A = [list(map(int, input().split())) for _ in range(9)]

Max_value = A[0][0]
row = 1
col = 1

for i in range(len(A)):
  for j in range(len(A)):
    if A[i][j] > Max_value:
      Max_value = A[i][j]
      row = i + 1
      col = j + 1

print(Max_value)
print(row, col)
