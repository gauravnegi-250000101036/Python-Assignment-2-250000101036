# Assignment No. 2
# Question No. 28
# Python Programming Assignment - B.Tech CSE (2nd Year)

# Check whether a character is a vowel or consonant
character = input("Enter a single alphabet: ").lower()

if len(character) != 1 or not character.isalpha():
    print("Please enter one alphabet only.")
elif character in "aeiou":
    print("The character is a vowel.")
else:
    print("The character is a consonant.")
