"""
Tests the correctness of exact-match filtering,
numerical range filtering and combined searches.

Uses fictional book records with known values to
compare expected results with actual search results.

Displays PASS or FAIL messages in the terminal.
"""

from book import Book
from match_filtering import MatchFiltering
from range_filtering import RangeFiltering


def check_results(test_name, matches, expected_ids):
    """
    Compares the actual search results with the expected results.

    Extracts the book IDs from the matching books and checks
    whether the expected books have been returned.

    Displays the test name, expected results, actual results
    and whether the test has passed or failed.

    Args:
        test_name: A descriptive name for the test.
        matches: The list of books returned by the search.
        expected_ids: The list of expected book IDs.
    """

    print(f"\n{test_name}")

    actual_ids = []

    for book in matches:
        actual_ids.append(book.book_id)

    print("Expected results:", expected_ids)
    print("Actual results:", actual_ids)

    if (len(actual_ids) == len(expected_ids)
            and set(actual_ids) == set(expected_ids)):
        print("Test result: PASS")
    else:
        print("Test result: FAIL")


# Create fictional book records with known values.
books = [
    Book({
        "bookId": "B001",
        "title": "The Lost Kingdom",
        "author": "John Smith",
        "genres": "['Fantasy', 'Adventure']",
        "pages": "50",
        "publishDate": "01/01/2000",
        "rating": "4.5",
        "price": "10.00",
        "characters": "['Arthur', 'Merlin']"
    }),
    Book({
        "bookId": "B002",
        "title": "The Dark Forest",
        "author": "John Smith",
        "genres": "['Fantasy', 'Horror']",
        "pages": "51",
        "publishDate": "01/01/2005",
        "rating": "4.0",
        "price": "15.00",
        "characters": "['Arthur', 'James']"
    }),
    Book({
        "bookId": "B003",
        "title": "Hidden Secrets",
        "author": "Mary Jones",
        "genres": "['Mystery', 'Fiction']",
        "pages": "100",
        "publishDate": "01/01/2010",
        "rating": "3.5",
        "price": "20.00",
        "characters": "['Sarah', 'James']"
    }),
    Book({
        "bookId": "B004",
        "title": "The Last Adventure",
        "author": "David Brown",
        "genres": "['Adventure', 'Fiction']",
        "pages": "101",
        "publishDate": "01/01/2015",
        "rating": "5.0",
        "price": "25.00",
        "characters": "['Arthur', 'Sarah']"
    }),
    Book({
        "bookId": "B005",
        "title": "Unknown Journey",
        "author": "Mary Jones",
        "genres": "['Fantasy']",
        "pages": "",
        "publishDate": "",
        "rating": "",
        "price": "",
        "characters": "[]"
    })
]

# Initialise exact-match filtering using the fictional books.
match_filter = MatchFiltering(books)

# Build the dictionaries required for indexed searching.
match_filter.build_index()

print("\nEXACT-MATCH FILTERING TESTS")


matches = match_filter.search("title", "The Lost Kingdom")
expected_ids = ["B001"]
check_results("TEST 1: Exact title search", matches, expected_ids)

matches = match_filter.search("author", "John Smith")
expected_ids = ["B001", "B002"]
check_results("TEST 2: Author search", matches, expected_ids)

matches = match_filter.search("genres", "Fantasy")
expected_ids = ["B001", "B002", "B005"]
check_results("TEST 3: Genre search", matches, expected_ids)

matches = match_filter.search("characters", "Arthur")
expected_ids = ["B001", "B002", "B004"]
check_results("TEST 4: Character search", matches, expected_ids)

matches = match_filter.search("author", "JOHN SMITH")
expected_ids = ["B001", "B002"]
check_results("TEST 5: Case-insensitive search", matches, expected_ids)

matches = match_filter.search("author", "  John Smith  ")
expected_ids = ["B001", "B002"]
check_results("TEST 6: Surrounding spaces", matches, expected_ids)

matches = match_filter.search("title", "The Lost")
expected_ids = []
check_results("TEST 7: Partial title search", matches, expected_ids)

matches = match_filter.search("title", "Non-existent Book")
expected_ids = []
check_results("TEST 8: Non-existent title", matches, expected_ids)

matches = match_filter.search("title", "")
expected_ids = []
check_results("TEST 9: Empty search value", matches, expected_ids)

matches = match_filter.search("publisher", "Example Publisher")
expected_ids = []
check_results("TEST 10: Invalid searchable field", matches, expected_ids)

print("\nTEST 11: Book ID lookup")

selected_book = match_filter.find_by_id("B003")

print("Expected book ID: B003")

if selected_book is not None:
    print("Actual book ID:", selected_book.book_id)

    if selected_book.book_id == "B003":
        print("Test result: PASS")
    else:
        print("Test result: FAIL")
else:
    print("Book not found.")
    print("Test result: FAIL")

print("\nTEST 12: Unknown book ID")

selected_book = match_filter.find_by_id("B999")

print("Expected result: None")
print("Actual result:", selected_book)

if selected_book is None:
    print("Test result: PASS")
else:
    print("Test result: FAIL")


# Initialise numerical range filtering using the fictional books.
range_filter = RangeFiltering(books)

# Build the sorted indexes required for binary searching.
range_filter.build_indexes()

print("\nNUMERICAL RANGE FILTERING TESTS")

matches = range_filter.search("pages", 51, 100)
expected_ids = ["B002", "B003"]
check_results("TEST 13: Inclusive page boundaries", matches, expected_ids)

matches = range_filter.search("pages", 100, 100)
expected_ids = ["B003"]
check_results("TEST 14: Equal minimum and maximum", matches, expected_ids)

matches = range_filter.search("pages", 100, None)
expected_ids = ["B003", "B004"]
check_results("TEST 15: No maximum limit", matches, expected_ids)

matches = range_filter.search("pages", None, 51)
expected_ids = ["B001", "B002"]
check_results("TEST 16: No minimum limit", matches, expected_ids)

matches = range_filter.search("pages", 200, 300)
expected_ids = []
check_results("TEST 17: No matching page counts", matches, expected_ids)

matches = range_filter.search("pages", None, None)
expected_ids = ["B001", "B002", "B003", "B004"]
check_results("TEST 18: Missing page counts", matches, expected_ids)

matches = range_filter.search("pages", 100, 50)
expected_ids = []
check_results("TEST 19: Reversed range boundaries", matches, expected_ids)

matches = range_filter.search("rating", 4.0, 4.5)
expected_ids = ["B001", "B002"]
check_results("TEST 20: Rating range", matches, expected_ids)

matches = range_filter.search("price", 15.00, 25.00)
expected_ids = ["B002", "B003", "B004"]
check_results("TEST 21: Price range", matches, expected_ids)

matches = range_filter.search("publication_year", 2005, 2010)
expected_ids = ["B002", "B003"]
check_results("TEST 22: Publication-year range", matches, expected_ids)

matches = range_filter.search("weight", 10, 20)
expected_ids = []
check_results("TEST 23: Invalid numerical field", matches, expected_ids)
