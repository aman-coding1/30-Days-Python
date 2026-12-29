a = [1, 2, 3]
b = a
a.append(4)
print(b)

# Output:
# [1, 2, 3, 4]
#
# Explanation:
# b = a does not create a new list. Both names point to the same list.
# So, when 4 is appended through a, the change is also visible through b.
