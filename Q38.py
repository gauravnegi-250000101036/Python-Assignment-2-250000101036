# Assignment No. 2
# Question No. 38
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate the sum of digits of a number
number = abs(int(input("Enter an integer: ")))
total = 0

while number > 0:
    total += number % 10
    number //= 10

print("Sum of digits =", total)
