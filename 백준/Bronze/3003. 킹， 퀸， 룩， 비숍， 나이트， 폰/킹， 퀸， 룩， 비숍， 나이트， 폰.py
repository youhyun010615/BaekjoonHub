chess = [1, 1, 2, 2, 2, 8]

box_chess = list(map(int, input().split()))

for c, bc in zip(chess, box_chess):
  print(c-bc, end=" ")