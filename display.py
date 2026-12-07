"""Formats and displays Book Wise results in the terminal."""

from textwrap import fill, wrap

RESET = "\033[0m"
CYAN = "\033[36m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
RED = "\033[31m"
MAGENTA = "\033[35m"


def print_error(message):
    """Displays an error message in red."""
    print(f"{RED}{message}{RESET}")


def print_book_detail(label, value, colour=""):
    """Prints a book detail with wrapped lines aligned under its value."""
    prefix = f"  {label:<11}"
    lines = wrap(str(value), width=76 - len(prefix)) or [""]

    for line in lines:
        if colour:
            line = f"{colour}{line}{RESET}"

        print(prefix + line)
        prefix = " " * len(prefix)


def display_results(matches):
    """Shows matching books in batches of ten."""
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
