N, M = map(int, input().split())

basket = [0] * N

for n in range(N):
  basket[n] = n+1
  

for _ in range(M):
  i, j = map(int, input().split())
  basket[i-1], basket[j-1] = basket[j-1 ], basket[i-1]

print(*basket)