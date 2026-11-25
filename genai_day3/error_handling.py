import requests

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url,
     timeout=10
    )
    
    response.raise_for_status()
    
    users = response.json()
    
    print(users)
    print("Users retrieved Successfully")
    
except requests.exceptions.Timeout:
    print("Request time out")
    
except requests.exceptions.HTTPError as e:
    print(f"HTTP error {e}")
    
except requests.exceptions.RequestException as e:
    print(f"Request failed {e}")
    
except ValueError as e:
    print(f"Invalid JSON response")
    
    
    