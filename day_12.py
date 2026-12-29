a = 1234
b = 0
while a > 0:
    b = b * 10 + a % 10
    a //= 10
print(b)
