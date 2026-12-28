x = int(input())

diagonal = 1

while x > diagonal:
    x -= diagonal
    diagonal += 1

# 이제 x는 해당 대각선에서 몇 번째인지 나타냄
if diagonal % 2 == 0:
    numerator = x
    denominator = diagonal - x + 1
else:
    numerator = diagonal - x + 1
    denominator = x

print(f"{numerator}/{denominator}")