"""
Book Wise - Main Application Module

Manages the command-line interface and controls the
main execution of the Book Wise application.

Coordinates data loading, object initialisation,
index construction, menu navigation and search operations.

Provides access to exact-match searches, numerical range
searches, advanced searches using multiple filters and
similarity-based book recommendations.

Uses the searching and recommendation components to
retrieve matching books and the display component
to present the results.

Measures the execution time of page-count searches
and displays the measured time in milliseconds.

Continues running until the user chooses to exit
the application.
"""

from time import monotonic
from data_loader import DataLoader
from display import MAGENTA, RESET, YELLOW, display_results, print_error
from match_filtering import MatchFiltering
from range_filtering import RangeFiltering
from search_input import choose_page_range
from search_menu import (
    combined_search,
    run_individual_search,
    run_similarity_search
)
from similarity_discovery import SimilarityDiscovery
from top_k import TopK

# Maps each menu option to a display label and Book attribute.
# This reduces repetitive conditional statements
# when processing individual search requests.
SEARCH_OPTIONS = {
    "1": ("Title", "title"),
    "2": ("Author", "author"),
    "3": ("Genre", "genres"),
    "4": ("Page count", "pages"),
    "5": ("Publication year", "publication_year"),
    "6": ("Rating", "rating"),
    "7": ("Price", "price"),
    "8": ("Character name", "characters")
}


def show_menu():
    """
    Displays the main menu of the Book Wise application.

    Prints a welcome message and the available search options.

    Loops through the SEARCH_OPTIONS dictionary to display
    each menu number and its corresponding label.

    Ignores the searchable field because it is only required
    when performing a search, not when displaying the menu.

    Displays additional options for advanced searches,
    similarity-based recommendations and exiting the application.

    Uses the YELLOW colour constant to highlight menu numbers
    and the RESET constant to restore the default terminal colour.

    Returns:
        None. Displays the main menu directly to the terminal.
    """
    print("\nWELCOME TO BOOK WISE")
    print("Please select a category for your book search:\n")

    # Displays the menu number and label, ignoring the search field.
    for number, (label, _) in SEARCH_OPTIONS.items():
        print(f"{YELLOW}{number}.{RESET} {label}")

    print(f"{YELLOW}9.{RESET} Advanced search")
    print(f"{YELLOW}10.{RESET} Similar books")
    print(f"{YELLOW}0.{RESET} Exit")


def main():
    """
    Controls the main execution of the Book Wise application.

    Loads book records from the best_books.csv dataset using
    the DataLoader component.

    Displays an error message and closes the application
    if no valid books are available.

    Displays the total number of successfully loaded books.

    Initialises the exact-match filtering, numerical range
    filtering and similarity discovery components using
    the same collection of Book objects.

    Builds the exact-match indexes, book identifier index
    and sorted numerical indexes before displaying the menu.

    Uses a while loop to repeatedly display the main menu
    and collect the user's selected option.

    Handles the available menu options as follows:

    Options 1 to 8:
    Perform individual searches using the selected
    book attribute.

    Option 4:
    Allows the user to select a predefined page-count
    range and retrieves matching books using the
    numerical range filtering component.

    Option 9:
    Performs an advanced search using multiple filters
    and displays the combined matching results.

    Option 10:
    Allows the user to find books by the same author
    or books with similar page counts.

    Option 0:
    Exits the application.

    Measures the execution time of page-count searches using
    the monotonic function and converts the measured time
    into milliseconds.

    Uses the display_results function to present matching
    books and the print_error function to display errors.

    Displays an error message when an invalid menu option
    is entered.

    Continues running until the user chooses to exit.

    Returns:
        None. Manages the application and displays information
        directly to the user.
"""

    books = DataLoader().load_books("best_books.csv")

    if not books:
        print_error("No book records available. Application closed.")
        return
    print(f"Loaded {len(books)} books.")

    # Initialises the filtering and recommendation objects using
    # the same collection of books to avoid repeated data loading.
    # Builds the exact-match and book ID indexes before opening the menu.

    match_filter = MatchFiltering(books)
    range_filter = RangeFiltering(books)
    match_filter.build_index()
    range_filter.build_indexes()

    similarity = SimilarityDiscovery(
        books,
        match_filter,
        range_filter,
        TopK()
    )

    choice = ""

    while choice != "0":
        show_menu()
        choice = input("\nChoose an option: ").strip()

        if choice == "0":
            print("Thank you for using Book Wise.")

        elif choice == "4":
            # Gets the user's choice and the selected page-count range.
            page_choice, page_range = choose_page_range()

            # Exits the application if the user selects 0.
            if page_choice == "0":
                break

            # Only performs a search if a page range has been selected.
            if page_range is not None:

                # Extracts the minimum and maximum page counts.
                minimum, maximum = page_range

            # Measure the execution time of the page-count search.
            start_time = monotonic()
            matches = range_filter.search("pages", minimum, maximum)
            search_time_ms = (monotonic() - start_time) * 1000

            display_results(matches)
            print(f"{MAGENTA}Search time: {search_time_ms:.4f} ms{RESET}")

        elif choice == "9":
            matches = combined_search(
                match_filter, range_filter, SEARCH_OPTIONS)

            if matches is not None:
                display_results(matches)

        elif choice == "10":
            run_similarity_search(match_filter, similarity)

        elif choice in SEARCH_OPTIONS:
            label, field = SEARCH_OPTIONS[choice]
            run_individual_search(match_filter, range_filter, label, field)

        else:
            print_error("Please choose a valid option.")


if __name__ == "__main__":
    main()
