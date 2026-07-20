def email_details(email):

    if "@" in email and "." in email:
        username = email.split("@")[0]
        domain = email.split("@")[1]

        print(f"Username: {username}")
        print(f"Domain: {domain}")
        print("Status: Valid Email")

    else:
        print("Status: Invalid Email")


email_details("jay@test.com")
email_details("invalidemail")