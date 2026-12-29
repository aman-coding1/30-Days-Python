def func(x, y=[]):
    y.append(x)
    return y

print(func(1))
print(func(2))
print(func(3, []))
print(func(4))

# Output:
# [1]
# [1, 2]
# [3]
# [1, 2, 4]
#
# Explanation:
# The default list y=[] is created once and reused whenever y is omitted.
# The first call adds 1, and the second call adds 2 to that same list.
# The third call passes a new empty list explicitly, so it returns [3]
# without changing the default list. The fourth call reuses the default
# list and adds 4, making [1, 2, 4].
