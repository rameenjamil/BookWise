"""
Manages user input and validation for the Book Wise application.

Provides functions for selecting predefined page-count ranges,
entering custom numerical ranges and selecting a book for
similarity-based recommendations.

Validates user input before passing search criteria to the
searching components.

Displays error messages when invalid values are entered
and allows users to return to the previous menu.

Separates user input and validation from the searching
algorithms to keep the application organised and easier
to maintain.
"""

from display import print_error


def choose_page_range():
    """
    Displays a menu containing predefined page-count ranges
    and allows the user to select a range.

    Stores the available page-count ranges in a dictionary,
    where each menu option is associated with a minimum
    and maximum page count.

    Provides the following page-count ranges:

    1: 0 to 50 pages.
    2: 51 to 100 pages.
    3: 101 to 200 pages.
    4: 201 pages or more.

    Uses None as the maximum value for option 4 because
    there is no upper page-count limit.

    Removes surrounding spaces from the user's input.

    Displays an error message and repeats the menu if
    the user enters an invalid option.

    Allows the user to return to the main menu by selecting
    option 5 or exit the application by selecting option 0.

    Returns:
        A tuple containing the selected menu option and
        its corresponding page-count range.

        If option 0 or 5 is selected, returns the selected
        option and None instead of a page-count range.
    """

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
    """
    Allows the user to enter a custom numerical search range
    for a selected book attribute.

    Supports page count, publication year, rating and price.

    Uses a dictionary to associate each numerical field
    with a user-friendly label displayed in the terminal.

    Asks the user to enter a minimum and maximum value,
    removing surrounding spaces from both inputs.

    Allows the user to go back by pressing Enter without
    providing a value at either prompt.

    Converts page counts and publication years into integers,
    while ratings and prices are converted into floating-point
    numbers to support decimal values.

    Handles ValueError exceptions when the entered values
    cannot be converted into the required numerical type.

    Validates the entered values using the following rules:

    Page count:
    Both values must be zero or greater.

    Publication year:
    Both values must be at least 1.

    Rating:
    Both values must be between 0 and 5.

    Price:
    Both values must be finite numbers of zero
    or greater.

    Also checks that the minimum value is less than or
    equal to the maximum value.

    Displays an appropriate error message if any validation
    rule fails.

    Args:
        field: The numerical book attribute to search.
            Supported fields are pages, publication_year,
            rating and price.

    Returns:
        A tuple containing the validated minimum and
        maximum numerical values.

        None if the user enters invalid values or chooses
        to go back without completing the input.
    """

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
    """
    Allows the user to select a book for similarity-based
    recommendations.

    Asks the user to enter the full title of a book and
    removes surrounding spaces from the input.

    Returns None if the user presses Enter without
    providing a title.

    Uses the exact-match filtering component to search
    for books with the entered title.

    Displays an error message and returns None if no
    matching books are found.

    If only one matching book is found, returns that
    book directly without asking for further selection.

    If multiple books share the same title, displays
    a numbered list containing each book's title,
    publication year, author and page count.

    Displays alternative text when publication years
    or page counts are missing.

    Asks the user to select a book by entering its
    corresponding menu number.

    Converts the entered number into an integer and
    handles ValueError exceptions if the conversion fails.

    Checks that the selected number is within the
    available range of matching books.

    Subtracts one from the selected number to convert
    the menu number into the corresponding list position.

    Args:
        match_filter: The MatchFiltering object used to
            perform exact-match searches by book title.

    Returns:
        The selected Book object.

        None if no matching books are found, the user
        enters an invalid selection or chooses to go back.
    """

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
