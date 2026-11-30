# Program to find anagram groups in a tuple of strings

tup = tuple(input("Enter elements: ").split())

dic = {}

# Group words based on sorted characters
for el in tup:
    key = "".join(sorted(el))

    if key in dic:
        dic[key].append(el)
    else:
        dic[key] = [el]

# Convert dictionary values into tuples
for key in dic:
    dic[key] = tuple(dic[key])

# Display anagram groups
print("Anagram groups:", dic)