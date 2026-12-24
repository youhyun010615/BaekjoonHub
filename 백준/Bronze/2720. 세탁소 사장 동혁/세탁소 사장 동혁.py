T = int(input())
coins = (25, 10, 5, 1)

for _ in range(T):
  change = int(input())
  counts = []

  for coin in coins:
    count, change = divmod(change, coin)
    counts.append(count)

  print(*counts)
