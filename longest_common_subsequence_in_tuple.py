# Program to find the Longest Common Subsequence (LCS)

tup1 = tuple(map(int, input("Enter first tuple: ").split()))
tup2 = tuple(map(int, input("Enter second tuple: ").split()))

# Create the DP table
dp = [[0] * (len(tup2) + 1) for _ in range(len(tup1) + 1)]

# Fill the DP table
for i in range(1, len(tup1) + 1):
    for j in range(1, len(tup2) + 1):

        if tup1[i - 1] == tup2[j - 1]:
            dp[i][j] = dp[i - 1][j - 1] + 1

        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

# Reconstruct the LCS
i = len(tup1)
j = len(tup2)

result = []

while i > 0 and j > 0:

    if tup1[i - 1] == tup2[j - 1]:
        result.append(tup1[i - 1])
        i -= 1
        j -= 1

    elif dp[i - 1][j] > dp[i][j - 1]:
        i -= 1

    else:
        j -= 1

# Reverse the result to get the correct order
result.reverse()

# Display the result
print("Longest common subsequence:", tuple(result))
print("Length:", len(result))