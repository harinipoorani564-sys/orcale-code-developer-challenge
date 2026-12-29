password = "1234"
attempts = 3

while attempts > 0:
    user = input("Enter password: ")

    if user == password:
        print("Access Granted")
        break
    else:
        attempts = attempts - 1
        print("Incorrect Password")
        print("Attempts remaining:", attempts)

if attempts == 0:
    print("Access Denied")
    