# Assignment No. 2
# Question No. 37
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Count the number of digits in an integer
number = abs(int(input("Enter an integer: ")))

count = 1 if number == 0 else 0
while number > 0:
    count += 1
    number //= 10

print("Number of digits =", count)
