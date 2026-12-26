n = int(input())

layer = 1  # 현재 층
last = 1   # 현재 층의 마지막 방 번호

while n > last:
    last += 6 * layer
    layer += 1

print(layer)