# Assignment No. 2
# Question No. 36
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Reverse an integer using a while loop
number = int(input("Enter an integer: "))
temp = abs(number)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

if number < 0:
    reverse = -reverse

print("Reversed number =", reverse)
