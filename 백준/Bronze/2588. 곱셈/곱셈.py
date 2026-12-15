A = int(input())
B = int(input())

B_a = B % 10
B_b = (B % 100) // 10
B_c = B // 100

print(A * B_a)
print(A * B_b)
print(A * B_c)
print(A * B)