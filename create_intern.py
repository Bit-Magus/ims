from getpass import getpass
from db import get_db

def create_intern():
    db = get_db()

    # Collect intern data
    name = input("Enter Intern's Name: ")
    intern_id = input("Enter Intern ID: ")
    username = input("Enter Username: ")
    password = getpass("Enter Password: ")

    # Store intern data in MongoDB
    intern_data = {
        "name": name,
        "intern_id": intern_id,
        "username": username,
        "password": password  # You can hash the password later
    }

    db.interns.insert_one(intern_data)
    print("Intern data inserted successfully!")

if __name__ == "__main__":
    create_intern()
