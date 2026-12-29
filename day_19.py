print(bool(0), bool(""), bool("Hello"))

# Output:
# False False True
#
# Explanation:
# bool(0) is False because zero is considered false.
# bool("") is False because an empty string is considered false.
# bool("Hello") is True because a non-empty string is considered true.
