x = [1, 2, 3]
y = x
y.remove(2)
print(x)

# Output:
# [1, 3]
#
# Explanation:
# y = x makes y and x refer to the same list; it does not copy it.
# remove(2) changes that shared list, so printing x shows [1, 3].
