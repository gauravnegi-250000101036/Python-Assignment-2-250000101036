# Assignment No. 2
# Question No. 27
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Assign a grade according to student marks
marks = float(input("Enter marks out of 100: "))

if marks < 0 or marks > 100:
    print("Please enter marks between 0 and 100.")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Grade: F (Fail)")
