"""Reads and validates search choices from the terminal."""

from display import print_error


def choose_page_range():
    """Returns a page-count preset or a menu navigation choice."""
    page_ranges = {
        "1": (0, 50),
        "2": (51, 100),
        "3": (101, 200),
        "4": (201, None)
    }
    choice = ""

    while choice not in ("0", "5"):
        print("\nPAGE COUNT SEARCH")
        print("1. 0-50 pages")
        print("2. 51-100 pages")
        print("3. 101-200 pages")
        print("4. Over 200 pages")
        print("5. Back to main menu")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice in page_ranges:
            return choice, page_ranges[choice]

        if choice not in ("0", "5"):
            print_error("Please choose a valid option.")

    return choice, None


def choose_numeric_range(field):
    """Returns a valid minimum and maximum, or None to go back."""
    labels = {
        "pages": "Page count",
        "publication_year": "Publication year",
        "rating": "Rating",
        "price": "Price"
    }
    whole_number_fields = ("pages", "publication_year")
    label = labels[field]

    print(f"\n{label.upper()} SEARCH")
    print("Press Enter at either prompt to go back.")

    minimum_text = input(f"Enter minimum {label.lower()}: ").strip()
    if not minimum_text:
        return None

    maximum_text = input(f"Enter maximum {label.lower()}: ").strip()
    if not maximum_text:
        return None

    try:
        if field in whole_number_fields:
            minimum = int(minimum_text)
            maximum = int(maximum_text)
        else:
            minimum = float(minimum_text)
            maximum = float(maximum_text)
    except ValueError:
        if field in whole_number_fields:
            print_error(f"Please enter whole numbers for {label.lower()}.")
        else:
            print_error("Please enter valid numbers.")
        return None

    if field == "pages" and min(minimum, maximum) < 0:
        print_error("Page counts must be zero or greater.")
        return None

    if field == "publication_year" and min(minimum, maximum) < 1:
        print_error("Publication years must be at least 1.")
        return None

    if field == "rating" and not (0 <= minimum <= 5 and 0 <= maximum <= 5):
        print_error("Ratings must be between 0 and 5.")
        return None

    if field == "price":
        if not (0 <= minimum < float("inf") and
                0 <= maximum < float("inf")):
            print_error("Please enter valid prices of zero or greater.")
            return None

    if minimum > maximum:
        print_error("The minimum must be less than or equal to the maximum.")
        return None

    return minimum, maximum


def choose_book_for_similarity(match_filter):
    """Finds a book by title and lets the user choose between matches."""
    title = input(
        "\nEnter the full book title, or press Enter to go back: "
    ).strip()

    if not title:
        return None

    books = match_filter.search("title", title)

    if not books:
        print_error("No books found with that exact title.")
        return None

    if len(books) == 1:
        return books[0]

    print("\nSeveral books share that title. Choose one:")

    for number, book in enumerate(books, start=1):
        year = book.publication_year
        if year is None:
            year = "Year unknown"

        pages = book.pages
        if pages is None:
            pages = "unknown"

        print(f"{number}. {book.title} ({year}) - {book.author} | Pages: {pages}")

    choice = input("Choose a number, or press Enter to go back: ").strip()

    if not choice:
        return None

    try:
        number = int(choice)
    except ValueError:
        print_error("Please enter a valid book number.")
        return None

    if not 1 <= number <= len(books):
        print_error("Please enter a valid book number.")
        return None

    # Menu numbers start at 1. List positions start at 0.
    return books[number - 1]
