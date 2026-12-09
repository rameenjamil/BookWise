"""
Book Wise - Data Preparation Testing Module

Tests the data preparation and validation processes
used in the Book Wise application.

Loads the complete best_books.csv dataset using the
DataLoader component to check the quality of the
processed book records.

Creates fictional book records containing invalid,
missing and repeated values to test the cleaning
and validation methods of the Book class.

Checks the following aspects of data preparation:

    Book IDs:
        Checks that all loaded book IDs are unique.

    Page counts:
        Checks that available page counts are positive.

    Ratings:
        Checks that available ratings are between 0 and 5.

    Prices:
        Checks that available prices are finite and
        non-negative.

    Publication years:
        Checks that available years are between 1 and 2026.

    Genres and characters:
        Checks that values are stored as lists containing
        non-empty strings without duplicate entries.

    Mandatory fields:
        Checks that records without a valid book ID
        or title are rejected and that missing authors
        do not make a record invalid.

Counts invalid, missing and duplicate values where
applicable and displays the results in the terminal.

Uses printed results for manual inspection rather
than automated assertions.

Helps verify that book records are correctly prepared
before being used for searching, filtering and
similarity-based recommendations.
"""

from book import Book
from data_loader import DataLoader

# Load the complete CSV dataset to check the quality
# of the book records after data cleaning and validation.

loader = DataLoader()
books = loader.load_books("best_books.csv",)

print(f"Loaded {len(books)} books.")

# Create a fictional CSV record containing invalid numerical
# values and duplicate genre and character entries to test
# the data cleaning methods of the Book class.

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
# Check that every loaded book has a unique book ID.
# Use a dictionary to track previously examined IDs
# and identify any duplicates remaining in the dataset.

book_ids = {}

for book in books:
    if book.book_id in book_ids:
        print("Duplicate ID found:", book.book_id)
    else:
        book_ids[book.book_id] = True

print("Unique book IDs:", len(book_ids))

# pages validation
# Check that all available page counts are positive.
# Count missing or rejected page counts separately
# from invalid page counts.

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
# Check that all available ratings are between 0 and 5.
# Count missing or rejected ratings separately
# from ratings outside the permitted range.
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
# Check that all available prices are finite numbers
# greater than or equal to zero.
# Count missing or rejected prices separately
# from invalid prices.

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
# Check that all available publication years are
# between 1 and 2026.
# Count missing or rejected publication years
# separately from invalid years.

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
# Check that genre information is stored as a list
# containing non-empty strings.
# Count invalid genre values, books without genres
# and duplicate genre entries within individual books.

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
# Check that character information is stored as a list
# containing non-empty strings.
# Count invalid character values, books without characters
# and duplicate character entries within individual books.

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
# Calculate the availability of valid numerical attributes.
total_books = len(books)

available_pages = total_books - missing_pages - invalid_pages
available_ratings = total_books - missing_ratings - invalid_ratings
available_prices = total_books - missing_prices - invalid_prices
available_years = total_books - missing_years - invalid_years

# Calculate the percentage of books containing valid information.
pages_percentage = available_pages / total_books * 100
ratings_percentage = available_ratings / total_books * 100
prices_percentage = available_prices / total_books * 100
years_percentage = available_years / total_books * 100

# Display the availability of numerical information.
print("\nDATA AVAILABILITY SUMMARY")
print("-----------------------------------")
print(f"Total books: {total_books:,}")
print(f"Page count: {available_pages:,} ({pages_percentage:.2f}%)")
print(f"Rating: {available_ratings:,} ({ratings_percentage:.2f}%)")
print(f"Publication year: {available_years:,} ({years_percentage:.2f}%)")
print(f"Price: {available_prices:,} ({prices_percentage:.2f}%)")
print("-----------------------------------")
print()
# Temporarily verify data parsing and type conversion.
for book in books[:5]:
    print("Title:", book.title)
    print("Pages:", book.pages, type(book.pages))
    print("Rating:", book.rating, type(book.rating))
    print("Price:", book.price, type(book.price))
    print("Publication year:", book.publication_year)
    print("Genres:", book.genres, type(book.genres))
    print("Characters:", book.characters, type(book.characters))
    print("-----------------------------------")


# Create fictional book records to test mandatory field
# validation under different conditions.
# Check that missing or blank book IDs and titles make
# records invalid, while missing authors are permitted.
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


# TODO 26: Verify exact matches, numerical range boundaries,
# and queries involving multiple filters.

# TODO 27: Verify similarity results, ties, unknown identifiers,
# missing page counts and collections with fewer than ten matches.

# TODO 28: Verify that baseline and improved approaches return
# equivalent results under the same matching and tie rules.
# Record query time, books examined and memory usage at scale.
