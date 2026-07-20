class User:

    def __init__(self, name, email):

        self.name = name
        self.email = email

    def login(self):
        print(f"{self.name} logged in.")

    def display(self):
        print(f"Name : {self.name}")
        print(f"Email: {self.email}")


class AdminUser(User):

    def delete_user(self):
        print("Admin deleted a user.")

    def login(self):
        print(f"Admin {self.name} logged in.")


class RegularUser(User):

    def view_profile(self):
        print("Viewing profile.")

    def login(self):
        print(f"Regular User {self.name} logged in.")


admin = AdminUser("Jay", "jay@test.com")
user = RegularUser("John", "john@test.com")

print("----- Admin -----")
admin.display()
admin.login()
admin.delete_user()

print("\n----- Regular User -----")
user.display()
user.login()
user.view_profile()