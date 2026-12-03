# Assignment No. 2
# Question No. 24
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Find the greatest among three numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest number =", a)
elif b >= a and b >= c:
    print("Greatest number =", b)
else:
    print("Greatest number =", c)
