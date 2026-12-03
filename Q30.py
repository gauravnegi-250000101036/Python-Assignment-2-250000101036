# Assignment No. 2
# Question No. 30
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Calculate electricity charges using slab rates and nested if statements
units = float(input("Enter electricity units consumed: "))

if units < 0:
    print("Units cannot be negative.")
else:
    if units <= 100:
        bill = units * 1.50
    elif units <= 200:
        bill = (100 * 1.50) + (units - 100) * 2.50
    elif units <= 300:
        bill = (100 * 1.50) + (100 * 2.50) + (units - 200) * 3.50
    else:
        bill = (100 * 1.50) + (100 * 2.50) + (100 * 3.50) + (units - 300) * 5.00

    print("Total electricity bill = Rs.", round(bill, 2))
