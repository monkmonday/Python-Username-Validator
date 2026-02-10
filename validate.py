username = input("Enter a username")

if len(username) >12:
    print("Your username can't be more than 12 characters")
elif not username.find(" ")==-1:
    print("youe username can't contain spaces")
elif not username.isalpha():
    print("your username can't contain numbers")
else:
    print(f"Hello {username}, Welcome to the world of Coding!!")