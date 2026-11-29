# Program to group words by their lengths

tup = tuple(input("Enter elements: ").split())

dic = {}

# Group words according to their lengths
for el in tup:
    length = len(el)

    if length in dic:
        dic[length].append(el)
    else:
        dic[length] = [el]

# Convert dictionary values into tuples
for key in dic:
    dic[key] = tuple(dic[key])

# Display the result
print("Grouped words:", dic)