try:
    username = input("Enter a username: ")

    if len(username) < 6:
        raise ValueError("Username must be at least 6 characters long")
    if not username.isalnum():
        raise ValueError("Username must be alphanumeric")

    print("Username accepted")

except ValueError as e:
    print(e)

finally:
    print("User validation finished")
