# Assignment No. 2
# Question No. 3
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate remainder without using the modulus operator
dividend = int(input("Enter dividend: "))
divisor = int(input("Enter divisor: "))

if divisor != 0:
    quotient = dividend // divisor
    remainder = dividend - (quotient * divisor)
    print("Remainder =", remainder)
else:
    print("Division by zero is not allowed.")
