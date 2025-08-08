from pymongo import MongoClient

# Set up MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce"]
collection = db["users"]


class ValidationError(Exception):
    pass


def validate_username(username):
    """Validate username: no spaces, max 30 characters, and uniqueness in DB."""
    if ' ' in username:
        raise ValidationError("Username cannot contain spaces.")
    if len(username) > 30:
        raise ValidationError("Username cannot exceed 30 characters.")

    # Check if username already exists in MongoDB
    if collection.find_one({"_id": username}):
        raise ValidationError("Username already exists.")


def validate_password(password):
    """Validate password: at least 8 characters, one uppercase, one lowercase, one number, and one special character."""
    special_characters = set("!@#$%^&*()_+={}[]|':;<>,.?/-")

    if len(password) < 8:
        raise ValidationError("Password must be at least 8 characters long.")
    if not any(char.isupper() for char in password):
        raise ValidationError("Password must contain at least one uppercase letter.")
    if not any(char.islower() for char in password):
        raise ValidationError("Password must contain at least one lowercase letter.")
    if not any(char.isdigit() for char in password):
        raise ValidationError("Password must contain at least one number.")
    if not any(char in special_characters for char in password):
        raise ValidationError("Password must contain at least one special character.")
