a = 1234
b = 0
while a > 0:
    b = b * 10 + a % 10
    a //= 10
print(b)

# Output:
# 4321
#
# Explanation:
# The loop takes the last digit with a % 10 and adds it to the end
# of b. Then a //= 10 removes the last digit from a. Repeating this
# reverses 1234 into 4321.
