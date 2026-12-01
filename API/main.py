
import requests
import json

# 1. API URL
URL = "https://jsonplaceholder.typicode.com/users"


# 2. Function to collect data
def collect_users():

    try:

        # Send GET request
        response = requests.get(URL, timeout=10)

        # Check HTTP errors
        response.raise_for_status()

        # Convert JSON to Python data
        users = response.json()

        # Extract required information
        collected_data = []

        for user in users:

            user_info = {
                "id": user.get("id"),
                "name": user.get("name"),
                "email": user.get("email"),
                "city": user.get("address", {}).get("city", "Unknown")
            }

            collected_data.append(user_info)

        return collected_data

    except requests.exceptions.RequestException as error:

        print("API Error:", error)
        return []

    except ValueError as error:

        print("JSON Error:", error)
        return []


# 3. Function to save data
def save_data(data):

    with open("users.json", "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)

    print("Data saved successfully!")


# 4. Main function
def main():

    print("Starting API Data Collection...")

    users = collect_users()

    if users:

        print("Total users collected:", len(users))

        save_data(users)

    else:

        print("No data collected.")


if __name__ == "__main__":
    main()
