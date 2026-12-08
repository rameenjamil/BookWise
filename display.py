"""
Manages the formatting and presentation of Book Wise
search results in the terminal.

Defines colour constants to improve the readability of
book information, search results and error messages.

Provides functions for displaying error messages and
formatting individual book attributes.

Wraps long text across multiple lines while maintaining
consistent alignment.

Displays matching books in groups of ten, allowing the
user to view additional results or return to the main menu.

Provides alternative text for missing book information.

Separates result presentation from the searching and
recommendation algorithms to keep the application
organised and easier to maintain.
"""
from textwrap import fill, wrap

RESET = "\033[0m"
CYAN = "\033[36m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
RED = "\033[31m"
MAGENTA = "\033[35m"


def print_error(message):
    """
    Displays an error message in red in the terminal.

    Uses the RED colour constant before the message and
    the RESET constant afterwards to restore the default
    terminal colour.

    Provides a consistent way of displaying error messages
    throughout the application.

    Args:
        message: The error message to display.

    Returns:
        None. Prints the error message directly to the terminal.
    """
    print(f"{RED}{message}{RESET}")


def print_book_detail(label, value, colour=""):
    """
    Displays an individual book attribute with consistent
    spacing and alignment.

    Creates a prefix containing the attribute label with
    a fixed amount of spacing.

    Converts the attribute value into a string and uses
    the wrap function to divide long values into multiple
    lines within the available display width.

    Displays the label alongside the first line of the value.

    Replaces the label with empty spaces for additional
    lines so that all lines remain aligned underneath
    the first line of the value.

    Applies the specified colour to the value if a colour
    is provided and restores the default terminal colour
    after each line.

    Args:
        label: The name of the book attribute to display,
            such as Author, Pages or Genres.
        value: The corresponding value of the book attribute.
        colour: An optional terminal colour applied to the
            value. Defaults to an empty string, meaning
            no additional colour is applied.

    Returns:
        None. Prints the formatted book attribute directly
        to the terminal.
    """

    prefix = f"  {label:<11}"
    lines = wrap(str(value), width=76 - len(prefix)) or [""]

    for line in lines:
        if colour:
            line = f"{colour}{line}{RESET}"

        print(prefix + line)
        prefix = " " * len(prefix)


def display_results(matches):
    """
    Displays matching books in groups of ten to make
    large search results easier to read and navigate.

    Displays an informational message if matches is None
    and an error message if the list of matches is empty.

    Calculates the total number of matching books and
    sets the maximum number of books displayed in each
    group to ten.

    Uses starting and ending positions to select the
    current group of books through list slicing.

    Displays the range of books currently being shown
    and the total number of matching books.

    For each book, displays its title, publication year,
    author, page count, price, rating, genres, characters
    and unique book ID.

    Replaces missing book information with suitable
    alternative text.

    Formats prices and ratings to two decimal places
    and displays ratings out of five.

    Converts genre and character lists into strings
    with values separated by commas.

    Uses the fill function to wrap long book titles
    and the print_book_detail function to display
    individual book attributes with consistent alignment.

    Uses terminal colours and separator lines to improve
    the readability of the displayed information.

    After displaying each group, allows the user to
    press Enter to view the next ten books or enter 0
    to return to the calling menu.

    Displays an error message and asks again if the
    user enters an invalid option.

    Continues displaying groups until all matching books
    have been shown or the user chooses to go back.

    Args:
        matches: A list of matching Book objects to display.
            May be an empty list if no books match the
            search criteria, or None if results are unavailable.

    Returns:
        None. Displays the matching books directly
        to the terminal.
    """

    if matches is None:
        print("\nSearch is still being built.")
        return

    if not matches:
        print_error("\nNo matching books found.")
        return

    total = len(matches)
    page_size = 10
    start = 0

    while start < total:
        end = min(start + page_size, total)
        print(f"\n{GREEN}Showing books {start + 1}-{end} of {total}:{RESET}")

        for book in matches[start:end]:
            year = book.publication_year
            if year is None:
                year = "Year unknown"

            pages = book.pages
            if pages is None:
                pages = "Unknown"

            price = "Unknown"
            if book.price is not None:
                price = f"{book.price:.2f}"

            rating = "Unknown"
            if book.rating is not None:
                rating = f"{book.rating:.2f} / 5"

            genres = ", ".join(book.genres) or "Unknown"
            characters = ", ".join(book.characters) or "None listed"

            print("\n" + "-" * 56)
            print(CYAN + fill(f"{book.title} ({year})", width=76) + RESET)
            print_book_detail("Author", book.author, YELLOW)
            print_book_detail("Pages", pages)
            print_book_detail("Price", price)
            print_book_detail("Rating", rating)
            print_book_detail("Genres", genres)
            print_book_detail("Characters", characters)
            print_book_detail("Book ID", book.book_id)

        if end == total:
            return

        choice = input(
            "\nPress Enter for more results, or type 0 to go back: "
        ).strip()

        while choice not in ("", "0"):
            print_error("Please press Enter or type 0.")
            choice = input(
                "Press Enter for more results, or type 0 to go back: "
            ).strip()

        if choice == "0":
            return

        # Starts the next group where the current group ended.
        start = end
