def validate_email(email):

    if "@" in email and "." in email and " " not in email:
        return True

    return False


def validate_password(password):

    if len(password) >= 8:
        return True

    return False


def login(email, password):

    correct_email = "admin@test.com"
    correct_password = "Python123"

    if email == correct_email and password == correct_password:
        return True

    return False


email = input("Enter Email: ")
password = input("Enter Password: ")


if not validate_email(email):
    print("Invalid Email Format")

elif not validate_password(password):
    print("Password must contain at least 8 characters")

elif login(email, password):
    print("Login Successful")

else:
    print("Invalid Email or Password")