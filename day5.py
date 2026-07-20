def validate_age(age):
    if age >= 18:
        return "Eligible to vote"
    return "Not eligible"


def validate_email(email):
    if "@" in email and "." in email:
        return "Valid Email"
    return "Invalid Email"


def validate_password(password):
    if len(password) >= 8:
        return "Strong Password"
    return "Weak Password"


print(validate_age(25))
print(validate_email("jay@test.com"))
print(validate_password("python123"))