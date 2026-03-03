# LIST (mutable)

a = [1, 2, 3]
print("Original list:", a)
# we are able to change the element at index 1
a[1] = 99
print("Modified list:", a)

# STRING (immutable)

s = "banana"
print("Original string:", s)

s[1] = "o"    # try to change character

# it gives: TypeError: 'str' object does not support item assignment
# the correct way to do it is:
s = "banana"
print("Original string:", s)

s = s.replace("a", "o")   # creates a new string
print("New string:", s)

# output: Original string: banana
# New string: bonono