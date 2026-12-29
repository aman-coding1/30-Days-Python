a = [[]] * 3 

a[0].append(1)  

print(a)

# Output:
# [[1], [1], [1]]
#
# Explanation:
# [[]] * 3 repeats references to the same inner list three times.
# Appending 1 through a[0] therefore changes the one shared list,
# which appears in all three positions.
