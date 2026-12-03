# Assignment No. 2
# Question No. 33
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate the sum of the first N natural numbers
n = int(input("Enter the value of N: "))

if n < 1:
    print("Please enter a positive integer.")
else:
    total = 0
    for number in range(1, n + 1):
        total += number
    print("Sum of first", n, "natural numbers =", total)
