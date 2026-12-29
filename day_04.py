def func(x=[]):
    x.append(1)
    return x

print(func())
print(func())

# Output:
# [1]
# [1, 1]
#
# Explanation:
# The default list x=[] is created once when the function is defined.
# Both calls reuse that same list, so the second call adds another 1
# to the list left by the first call.
