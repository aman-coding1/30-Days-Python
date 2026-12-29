for i in range(3):
    print(i)
else:
    print("Loop finished")

# Output:
# 0
# 1
# 2
# Loop finished
#
# Explanation:
# range(3) produces 0, 1, and 2. The for-else block runs its else part
# because the loop finishes normally without being stopped by break.
