
# Rod Cutting Problem using Dynamic Programming

def rod_cutting(price, n):
    # Create DP array
    dp = [0] * (n + 1)

    # Calculate maximum profit for each length
    for i in range(1, n + 1):
        for j in range(i):
            dp[i] = max(dp[i], price[j] + dp[i - j - 1])

    return dp[n]


# Main program
n = int(input("Enter rod length: "))

price = []
print("Enter prices for each length:")

for i in range(n):
    p = int(input(f"Price of length {i + 1}: "))
    price.append(p)

# Calculate maximum profit
result = rod_cutting(price, n)

print("Maximum Profit:", result)
