import requests

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()
        #print(response.status_code)

        users = response.json()
        return users

        '''
        for user in users:
            print(f'User ID: {user["id"]}')
            print(f'Name: {user["name"]}')
            print(f'Email: {      
                user["email"]}')
            print(f'City: {user["address"]["city"]}',
                end="\n\n"
            )
           ''' 
    except requests.exceptions.Timeout:
        print("Timeout occured")
        return []
        
    except requests.exceptions.HTTPError as e:
        print(f"Http error {e}")
        return []
        
    except requests.exceptions.JSONDecodeError as e:
        print(f"Invalid JSON response: {e}")
        return []

    except requests.exceptions.InvalidURL as e:
        print(f"Invalid URl {e}") 
        return []
    
    except requests.exceptions.RequestException as e:
        print(f"Invalid Request Exception {e}") 
        return []