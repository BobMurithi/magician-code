
print(
"""
+================================+
| Welcome to my game, muggle!    |
| Enter an integer number        |
| and guess what number I've     |
| picked for you.                |
| So, what is the secret number? |
+================================+
""")

#will ask the user to enter an integer number;
number = int(input("Pick a number: "))

magician = 8

if number == magician:
    print("You Must be magiC")

while number != magician:
     print("Your stuck in my loop")
