
# Program to merge overlapping intervals

import ast

# Take input as a tuple of intervals
tup = ast.literal_eval(input("Enter tuple: "))

# Sort intervals based on their starting points
t = sorted(tup)

# Store the first interval in the result list
result = [t[0]]

# Traverse the remaining intervals
for current_interval in t[1:]:

    # Check whether the current interval overlaps with the last interval
    if current_interval[0] <= result[-1][1]:

        # Merge overlapping intervals by updating the ending point
        result[-1] = (
            result[-1][0],
            max(result[-1][1], current_interval[1])
        )

    else:
        # Add the non-overlapping interval to the result list
        result.append(current_interval)

# Convert the result list into a tuple and display it
print("Merged intervals:", tuple(result))
