# Assignment No. 2
# Question No. 10
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Find the sum of digits of a two-digit number
number = abs(int(input("Enter a two-digit number: ")))

tens_digit = number // 10
units_digit = number % 10

print("Sum of digits =", tens_digit + units_digit)
