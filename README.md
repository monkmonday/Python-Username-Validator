👤 Python Username Validator

This Python program validates a username based on a few simple rules and gives feedback to the user if the username is invalid.

It’s designed as a beginner-friendly exercise to practice string methods and conditional logic in Python.

📄 File Structure
main.py
README.md

✅ Validation Rules

A username is considered valid if:

It is 12 characters or fewer

It does not contain spaces

It contains only alphabetic characters (no numbers or symbols)

If all conditions are satisfied, the program welcomes the user.

🛠️ How It Works

The user enters a username

The program checks:

Length using len()

Presence of spaces using find()

Alphabet-only characters using isalpha()

A message is printed explaining whether the username is valid or not

📄 Code Example
username = input("Enter a username")

if len(username) > 12:
    print("Your username can't be more than 12 characters")
elif not username.find(" ") == -1:
    print("your username can't contain spaces")
elif not username.isalpha():
    print("your username can't contain numbers")
else:
    print(f"Hello {username}, Welcome to the world of Coding!!")

▶️ How to Run

Make sure Python is installed

Open a terminal in the project folder

Run:

python main.py

📌 Example Output
Enter a username JohnDoe
Hello JohnDoe, Welcome to the world of Coding!!


Invalid example:

Enter a username john_doe12
your username can't contain numbers

🎯 Learning Objectives

This project helps practice:

String validation

Conditional statements (if / elif / else)

Input handling in Python

Writing user-friendly error messages
