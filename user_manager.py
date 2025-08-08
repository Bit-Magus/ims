from pymongo import MongoClient
import base64
from validation import ValidationError, validate_username, validate_password
from utils import get_password_with_asterisks

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce"]
collection = db["users"]
admin_collection = db["admin"]
books_collection = db["books"]
cart_collection = db["cart"]


class UserManager:
    def __init__(self):
        self.ensure_admin_exists()

    @staticmethod
    def encode_password(password):
        return base64.b64encode(password.encode("utf-8")).decode("utf-8")

    @staticmethod
    def decode_password(encoded_password):
        return base64.b64decode(encoded_password.encode("utf-8")).decode("utf-8")

    def ensure_admin_exists(self):
        existing_admin = admin_collection.find_one({"_id": "admin"})
        if not existing_admin:
            print("No admin found in database.")
            print("Creating admin credentials:")
            password = get_password_with_asterisks("Enter a strong admin password: ")
            try:
                validate_password(password)
            except ValidationError as e:
                print(f"Invalid password: {e}")
                return
            encoded_password = self.encode_password(password)
            admin_collection.insert_one({
                "_id": "admin",
                "password": encoded_password
            })
            print("Admin account created successfully.")

    def create_account(self):
        while True:
            username = input("Enter a username (no spaces, max 30 characters): ").strip()
            if username == "":
                print("Username cannot be blank. Please try again.")
                continue

            if collection.find_one({"username": username}):
                print("Username already exists.")
                continue

            try:
                validate_username(username)
                break
            except ValidationError as e:
                print(e)

        email = input("Enter your email: ")
        while "@" not in email or "." not in email:
            print("Invalid email format. Please try again.")
            email = input("Enter your email: ")

        if collection.find_one({"email": email}):
            print("Email already in use.")
            return

        phone = input("Enter your phone number (10 digits): ")
        while not phone.isdigit() or len(phone) != 10:
            print("Invalid phone number. Please enter a 10-digit number.")
            phone = input("Enter your phone number: ")

        if collection.find_one({"phone": phone}):
            print("Phone number already in use.")
            return

        while True:
            password = get_password_with_asterisks("Enter a strong password: ")
            try:
                validate_password(password)
                break
            except ValidationError as e:
                print(e)

        encoded_password = self.encode_password(password)
        collection.insert_one({
            "username": username,
            "email": email,
            "phone": phone,
            "password": encoded_password
        })
        print("Account created successfully!")

    def login(self):
        username = input("Enter your username: ").strip()
        user = collection.find_one({"username": username})
        if not user:
            print("Username does not exist.")
            return

        password = get_password_with_asterisks("Enter your password: ")
        if self.decode_password(user["password"]) == password:
            print("\nLogin successful!")
            print(f"Welcome {user['username']}")

            while True:
                print("\n--- MENU ---")
                print("1. View Available Books")
                print("2. Add Book to Cart")
                print("3. View My Cart")
                print("4. Logout")
                choice = input("Choose an option: ")

                if choice == "1":
                    self.display_books()
                elif choice == "2":
                    self.add_to_cart(username)
                elif choice == "3":
                    self.view_cart(username)
                elif choice == "4":
                    print("Logged out successfully!")
                    break
                else:
                    print("Invalid choice.")
        else:
            print("Incorrect password. Login failed.")

    def display_books(self):
        books = books_collection.find()
        print("\n--- Available Books ---")
        for book in books:
            print(f"\nBook ID: {book['book_id']}")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"Category: {book['category']}")
            print(f"Price: ₹{book['price']}")

    def add_to_cart(self, username):
        book_id = input("Enter the Book ID you want to add to cart: ").strip().upper()
        book = books_collection.find_one({"book_id": book_id})
        if not book:
            print("Book not found with the given Book ID.")
            return

        cart_collection.insert_one({
            "username": username,
            "book_id": book["book_id"],
            "title": book["title"],
            "author": book["author"],
            "price": book["price"]
        })
        print(f"'{book['title']}' added to cart.")

    def view_cart(self, username):
        items = cart_collection.find({"username": username})
        print("\n--- Your Cart ---")
        total = 0
        found = False
        for item in items:
            found = True
            print(f"\nTitle: {item['title']}")
            print(f"Author: {item['author']}")
            print(f"Price: ₹{item['price']}")
            total += item['price']
        if not found:
            print("Your cart is empty.")
        else:
            print(f"\nTotal Amount: ₹{total}")

    def admin_login(self):
        username = input("Enter admin username: ").strip()
        password = get_password_with_asterisks("Enter admin password: ")

        if username != "admin":
            print("Invalid admin username.")
            return

        admin_data = admin_collection.find_one({"_id": "admin"})
        if not admin_data:
            print("Admin credentials not found in database.")
            return

        stored_password = self.decode_password(admin_data["password"])
        if password == stored_password:
            print("\nAdmin login successful!")
            self.display_all_users()
        else:
            print("Incorrect password.")

    @staticmethod
    def display_all_users():
        users = collection.find()
        print("\n--- Registered Users ---")
        found = False
        for user in users:
            print(f"\nUsername: {user['username']}")
            print(f"Email: {user['email']}")
            print(f"Phone: {user['phone']}")
            found = True
        if not found:
            print("No users registered.")

    def update_details(self):
        username = input("Enter your username: ").strip()
        user = collection.find_one({"username": username})
        if not user:
            print("Username does not exist.")
            return

        password = get_password_with_asterisks("Enter your password: ")
        if self.decode_password(user["password"]) != password:
            print("Incorrect password.")
            return

        print("\nLogin successful. What would you like to update?")
        print("1. Update Email")
        print("2. Update Phone Number")
        choice = input("Choose an option: ")

        if choice == "1":
            new_email = input("Enter new email: ")
            while "@" not in new_email or "." not in new_email:
                print("Invalid email format.")
                new_email = input("Enter new email: ")

            if new_email == user["email"]:
                print("New email is the same as current. No changes made.")
                return

            if collection.find_one({"email": new_email, "username": {"$ne": username}}):
                print("This email is already in use by another account.")
                return

            collection.update_one({"username": username}, {"$set": {"email": new_email}})
            print("Email updated successfully.")

        elif choice == "2":
            new_phone = input("Enter new phone number (10 digits): ")
            while not new_phone.isdigit() or len(new_phone) != 10:
                print("Invalid phone number.")
                new_phone = input("Enter new phone number: ")

            if new_phone == user["phone"]:
                print("New phone number is the same as current. No changes made.")
                return

            if collection.find_one({"phone": new_phone, "username": {"$ne": username}}):
                print("This phone number is already in use by another account.")
                return

            collection.update_one({"username": username}, {"$set": {"phone": new_phone}})
            print("Phone number updated successfully.")
        else:
            print("Invalid choice.")

    def delete_account(self):
        username = input("Enter your username: ").strip()
        user = collection.find_one({"username": username})
        if not user:
            print("Username does not exist.")
            return

        password = get_password_with_asterisks("Enter your password: ")
        if self.decode_password(user["password"]) != password:
            print("Incorrect password.")
            return

        confirmation = input("Are you sure you want to delete your account? (yes/no): ").strip().lower()
        if confirmation != "yes":
            print("Account deletion cancelled.")
            return

        collection.delete_one({"username": username})
        print("Your account has been deleted successfully.")
