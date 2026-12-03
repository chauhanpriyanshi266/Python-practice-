# Program to perform binary search without using index()

tup = tuple(map(int, input("Enter elements: ").split()))
target = int(input("Enter target: "))

# Sort the tuple before performing binary search
t = tuple(sorted(tup))

low = 0
high = len(t) - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if t[mid] == target:
        found = True
        print("Element found at index:", mid)
        break

    elif t[mid] < target:
        low = mid + 1

    else:
        high = mid - 1

if not found:
    print("Element not found.")