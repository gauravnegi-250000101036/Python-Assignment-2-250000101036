# Assignment No. 2
# Question No. 2
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Demonstrate floor division and modulus operators
a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))

if b != 0:
    print("Floor division =", a // b)
    print("Modulus =", a % b)
else:
    print("Division by zero is not allowed.")
