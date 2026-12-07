
"""
Book Wise - Main Application Module

This module manages the command-line interface, user input,
menu navigation and the presentation of search results.

It coordinates data loading, exact-match filtering, range
filtering and similarity-based recommendations.

Development status:
Menu navigation and data loading are implemented.
Searching and recommendation algorithms are under development.
"""
from data_loader import DataLoader
from display import RESET, YELLOW, display_results, print_error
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

# Map each menu option to a display label and Book attribute.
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
    """Prints the main menu options."""

    print("\nWELCOME TO BOOK WISE")
    print("Please select a category for your book search:\n")

    for number, (label, field) in SEARCH_OPTIONS.items():
        print(f"{YELLOW}{number}.{RESET} {label}")

    print(f"{YELLOW}9.{RESET} Advanced search")
    print(f"{YELLOW}10.{RESET} Similar books")
    print(f"{YELLOW}0.{RESET} Exit")


def main():
    """ Load the complete dataset and prepare book records
     for searching and similarity-based recommendations.
     """

    books = DataLoader().load_books("best_books.csv")

    if not books:
        print_error("No book records available. Application closed.")
        return
    print(f"Loaded {len(books)} books.")

    # Initialise the filtering and recommendation objects using
    # the same collection of books to avoid repeated data loading.
    # Build the exact-match and book ID indexes before opening the menu.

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
            page_choice, bounds = choose_page_range()

            if page_choice == "0":
                break

            if bounds is not None:
                minimum, maximum = bounds
                matches = range_filter.search("pages", minimum, maximum)
                display_results(matches)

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
