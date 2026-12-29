x = 5
print([x for x in range(3)])
print(x)

# Output:
# [0, 1, 2]
# 5
#
# Explanation:
# The list comprehension creates a new list using the values 0, 1,
# and 2 from range(3). The x written inside the comprehension is local
# to that comprehension in Python 3, so the outer x remains 5.
