
import csv
import json
import os
import requests
from dotenv import load_dotenv

# Get project folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ----------------------------------
# STEP 1: Read employees.csv
# ----------------------------------

employees = []

csv_file = os.path.join(DATA_DIR, "employees.csv")

with open(csv_file, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Rows read:", len(employees))


# ----------------------------------
# STEP 2: Write employees.json
# ----------------------------------

employees_json = os.path.join(OUTPUT_DIR, "employees.json")

with open(employees_json, "w") as file:
    json.dump(employees, file, indent=4)

print("Employee data saved to employees.json")



# STEP 3: Find high earners

high_earners = []

for employee in employees:
    if int(employee["salary"]) > 50000:
        high_earners.append(employee)

# Write high earners into CSV

high_earners_csv = os.path.join(
    OUTPUT_DIR, "high_earners.csv"
)

with open(high_earners_csv, "w", newline="") as file:

    fieldnames = ["id", "name", "department", "salary"]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames,
        extrasaction="ignore"
    )

    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))

# ----------------------------------
# STEP 4: Load API key from .env
# ----------------------------------

env_file = os.path.join(BASE_DIR, ".env")

load_dotenv(env_file)

api_key = os.getenv("API_KEY")

print("API key loaded:", api_key is not None)


# ----------------------------------
# STEP 5: GET API request
# ----------------------------------

url = "https://jsonplaceholder.typicode.com/users"

users = []

try:

    response = requests.get(url, timeout=5)

    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 Users:")

    for user in users[:3]:

        print(
            user["id"],
            "-",
            user["name"],
            "-",
            user["email"]
        )

except requests.exceptions.Timeout:

    print("Request timed out!")

except requests.exceptions.ConnectionError:

    print("Connection error!")

except requests.exceptions.HTTPError as e:

    print("HTTP Error:", e)

except requests.exceptions.RequestException as e:

    print("API Error:", e)


# ----------------------------------
# STEP 6: Handle 404 error
# ----------------------------------

try:

    response = requests.get(
        url + "/9999",
        timeout=5
    )

    response.raise_for_status()

    print(response.json())

except requests.exceptions.Timeout:

    print("Request timed out!")

except requests.exceptions.ConnectionError:

    print("Connection error!")

except requests.exceptions.HTTPError:

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

    else:
        print("HTTP Error:", response.status_code)

except requests.exceptions.RequestException as e:

    print("API Error:", e)


# ----------------------------------
# STEP 7: Parse nested JSON
# ----------------------------------

user_details = []

for user in users:

    details = {
        "id": user.get("id"),
        "name": user.get("name"),
        "email": user.get("email"),
        "city": user.get("address", {}).get("city"),
        "company": user.get("company", {}).get("name")
    }

    user_details.append(details)


# ----------------------------------
# STEP 8: Save users.json
# ----------------------------------

users_json = os.path.join(OUTPUT_DIR, "users.json")

with open(users_json, "w") as file:

    json.dump(user_details, file, indent=4)

print("User data saved to users.json")
