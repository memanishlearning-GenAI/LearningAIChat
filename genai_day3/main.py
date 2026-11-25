import api_client

users = api_client.fetch_users()

for user in users:
    print(f'User ID: {user["id"]}')
    print(f'Name: {user["name"]}')
    print(f'Email: {user["email"]}')
    print(f'City: {user["address"]["city"]}',
            end="\n\n"
    )