from getpass import getpass
from db import get_db

def create_manager():
    db = get_db()

    # Collect manager data
    name = input("Enter Manager's Name: ")
    username = input("Enter Username: ")
    employeeID = input("Enter Employee ID: ")
    password = getpass("Enter Password: ")

    # Store manager data in MongoDB
    manager_data = {
        "name": name,
        "username": username,
        "employeeID": employeeID,
        "password": password  # You can hash the password later
    }

    db.managers.insert_one(manager_data)
    print("Manager data inserted successfully!")

if __name__ == "__main__":
    create_manager()
