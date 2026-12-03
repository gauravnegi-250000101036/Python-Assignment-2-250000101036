# Assignment No. 2
# Question No. 43
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Print multiplication tables from 1 to 10 using nested loops
for number in range(1, 11):
    print("\nTable of", number)
    for multiplier in range(1, 11):
        print(number, "x", multiplier, "=", number * multiplier)
