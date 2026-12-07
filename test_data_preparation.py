
"""
Book Wise - Data Preparation Testing Module

This module verifies data parsing, type conversion,
numerical validation and duplicate removal.

Tests are performed using both fictional invalid records
and the complete CSV dataset. Sample records are also
displayed for manual inspection.
"""
from book import Book
from data_loader import DataLoader

# Load the complete dataset for validation testing.
loader = DataLoader()
books = loader.load_books("best_books.csv",)

print(f"Loaded {len(books)} books.")

# fictional CSV record
test_row = {
    "bookId": "TEST001",
    "title": "Test Book",
    "author": "Test Author",
    "pages": "-50",
    "rating": "7.5",
    "price": "-10.99",
    "publishDate": "01/01/2035",
    "genres": "['Fantasy', 'Fantasy', 'Fiction']",
    "characters": "['John', 'John', 'Mary']"
}

test_book = Book(test_row)

print("Pages:", test_book.pages)
print("Rating:", test_book.rating)
print("Price:", test_book.price)
print("Publication year:", test_book.publication_year)
print("Genres:", test_book.genres)
print("Characters:", test_book.characters)

# bookId validation
book_ids = {}

for book in books:
    if book.book_id in book_ids:
        print("Duplicate ID found:", book.book_id)
    else:
        book_ids[book.book_id] = True

print("Unique book IDs:", len(book_ids))

# pages validation
invalid_pages = 0
missing_pages = 0

for book in books:
    if book.pages is None:
        missing_pages += 1
    elif book.pages <= 0:
        invalid_pages += 1

print("Invalid page counts:", invalid_pages)
print("Missing or rejected page counts:", missing_pages)

# rating validation
invalid_ratings = 0
missing_ratings = 0

for book in books:
    if book.rating is None:
        missing_ratings += 1
    elif not 0 <= book.rating <= 5:
        invalid_ratings += 1

print("Invalid ratings:", invalid_ratings)
print("Missing or rejected ratings:", missing_ratings)

# price validation
invalid_prices = 0
missing_prices = 0

for book in books:
    if book.price is None:
        missing_prices += 1
    elif not 0 <= book.price < float("inf"):
        invalid_prices += 1

print("Invalid prices:", invalid_prices)
print("Missing or rejected prices:", missing_prices)
print()
# publication year validation
invalid_years = 0
missing_years = 0

for book in books:
    if book.publication_year is None:
        missing_years += 1
    elif not 1 <= book.publication_year <= 2026:
        invalid_years += 1

print("Invalid publication years:", invalid_years)
print("Missing or rejected publication years:", missing_years)

print()
# genre validation
invalid_genres = 0
missing_genres = 0
duplicate_genres = 0

for book in books:
    if not isinstance(book.genres, list):
        invalid_genres += 1

    elif not book.genres:
        missing_genres += 1

    else:
        checked_genres = []

        for genre in book.genres:
            if not isinstance(genre, str) or not genre.strip():
                invalid_genres += 1

            if genre in checked_genres:
                duplicate_genres += 1
            else:
                checked_genres.append(genre)

print("Invalid genres:", invalid_genres)
print("Books without genres:", missing_genres)
print("Duplicate genre entries:", duplicate_genres)

# characters validation
invalid_characters = 0
missing_characters = 0
duplicate_characters = 0

for book in books:
    if not isinstance(book.characters, list):
        invalid_characters += 1

    elif not book.characters:
        missing_characters += 1

    else:
        checked_characters = []

        for character in book.characters:
            if not isinstance(character, str) or not character.strip():
                invalid_characters += 1

            if character in checked_characters:
                duplicate_characters += 1
            else:
                checked_characters.append(character)

print("Invalid characters:", invalid_characters)
print("Books without characters:", missing_characters)
print("Duplicate character entries:", duplicate_characters)

# Temporarily verify data parsing and type conversion.
# for book in books:
#     print("Title:", book.title)
#     print("Pages:", book.pages, type(book.pages))
#     print("Rating:", book.rating, type(book.rating))
#     print("Price:", book.price, type(book.price))
#     print("Publication year:", book.publication_year)
#     print("Genres:", book.genres, type(book.genres))
#     print("Characters:", book.characters, type(book.characters))
#     print("-----------------------------------")

# test mandatory field validation using functional records.

test_rows = [
    {"bookId": "TEST001", "title": "Test Book", "author": "Test Author"},
    {"bookId": "", "title": "Test Book", "author": "Test Author"},
    {"bookId": "TEST002", "title": "", "author": "Test Author"},
    {"bookId": "TEST003", "title": "Test Book", "author": ""},
    {"bookId": "TEST004", "title": "   ", "author": "Test Author"}
]

for row in test_rows:
    book = Book(row)

    print("Book ID:", book.book_id)
    print("Title:", book.title)
    print("Author:", book.author)
    print("Valid record:", book.is_valid())
    print("-----------------------------------")
