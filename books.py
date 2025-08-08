from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce"]
books_collection = db["books"]

# Clear existing books (optional)
books_collection.delete_many({})

# Trending Indian books with custom book_id
books = [
    {
        "book_id": "B001",
        "title": "Atomic Habits",
        "author": "James Clear",
        "category": "Self-help",
        "price": 499
    },
    {
        "book_id": "B002",
        "title": "Ikigai",
        "author": "Francesc Miralles and Hector Garcia",
        "category": "Philosophy",
        "price": 399
    },
    {
        "book_id": "B003",
        "title": "The Hidden Hindu",
        "author": "Akshat Gupta",
        "category": "Mythology Thriller",
        "price": 299
    },
    {
        "book_id": "B004",
        "title": "Do Epic Shit",
        "author": "Ankur Warikoo",
        "category": "Motivational",
        "price": 350
    },
    {
        "book_id": "B005",
        "title": "400 Days",
        "author": "Chetan Bhagat",
        "category": "Mystery/Thriller",
        "price": 280
    },
    {
        "book_id": "B006",
        "title": "The Psychology of Money",
        "author": "Morgan Housel",
        "category": "Finance",
        "price": 450
    },
    {
        "book_id": "B007",
        "title": "Wings of Fire",
        "author": "A.P.J. Abdul Kalam",
        "category": "Autobiography",
        "price": 270
    },
]

books_collection.insert_many(books)
print("Books inserted successfully!")
