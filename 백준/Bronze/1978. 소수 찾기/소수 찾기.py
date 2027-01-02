n = int(input())
numbers = list(map(int, input().split()))

count = 0

for num in numbers:
    divisor_count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            divisor_count += 1

    if divisor_count == 2:
        count += 1

print(count)