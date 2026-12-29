a = 456
while a > 0:
    b = a % 10
    print(b)
    a //= 10

# Output:
# 6
# 5
# 4
#
# Explanation:
# a % 10 gets the last digit of 456, so the loop prints 6 first.
# Integer division by 10 removes that last digit. The next digits
# are then 5 and 4.
