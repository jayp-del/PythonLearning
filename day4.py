test_users = [
    {
        "name": "John",
        "email": "john@test.com",
        "role": "Admin"
    },
    {
        "name": "Emma",
        "email": "emma@test.com",
        "role": "User"
    },
    {
        "name": "David",
        "email": "david@test.com",
        "role": "Tester"
    }
]

for user in test_users:
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("Role:", user["role"])
    print("-------------------")