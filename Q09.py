# Assignment No. 2
# Question No. 9
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Find the last digit of an integer using arithmetic operators
number = int(input("Enter an integer: "))
last_digit = abs(number) - (abs(number) // 10) * 10

print("Last digit =", last_digit)
