
from data_loader import DataLoader
from match_filtering import MatchFiltering
from range_filtering import RangeFiltering
from similarity_discovery import SimilarityDiscovery
from top_k import TopK


def choose_page_range():

    while True:
        print("\nPAGE COUNT SEARCH")
        print("1. 0-50 pages")
        print("2. 51-100 pages")
        print("3. 101-200 pages")
        print("4. Over 200 pages")
        print("5. Back to main menu")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice in ("0", "5"):
            return choice, None

        page_ranges = {
            "1": (0, 50),
            "2": (51, 100),
            "3": (101, 200),
            "4": (201, None)
        }

        if choice in page_ranges:
            return choice, page_ranges[choice]

        print("Please choose a valid option.")


def choose_numeric_range(field):

    # TODO 22: Ask the user for minimum and maximum values.
    # Convert the input into appropriate numerical data types.
    # Validate the input.
    # Return minimum and maximum as a tuple.

    print(f"{field} range input is still being built.")

    return None


def advanced_search(match_filter, range_filter):

    # TODO 23: Allow the user to enter multiple filters.
    # Call the appropriate filtering methods.
    # Combine the matching results.
    # Return books satisfying all selected conditions.

    pass


def display_results(matches):

    if matches is None:
        print("\nSearch is still being built.")

    elif not matches:
        print("\nNo matching books found.")

    else:
        print(f"\nFound {len(matches)} matching books:")

        for book in matches[:10]:
            print(f"{book.title} - {book.author}")

    # TODO 24: Display additional book information.
    # Allow the user to view further search results.


def main():

    # Load the CSV dataset
    loader = DataLoader()
    books = loader.load_books("best_books.csv", limit=20)

    print(f"Loaded {len(books)} books.")

    # Create objects
    match_filter = MatchFiltering(books)
    range_filter = RangeFiltering(books)
    top_k = TopK()

    similarity = SimilarityDiscovery(
        books,
        match_filter,
        range_filter,
        top_k
    )

    # TODO 21: Complete any required search preparation before
    # accepting user queries, according to the chosen design.

    search_options = {
        "1": ("Title", "title"),
        "2": ("Author", "author"),
        "3": ("Genre", "genres"),
        "4": ("Page count", "pages"),
        "5": ("Publication year", "publication_year"),
        "6": ("Rating", "rating"),
        "7": ("Price", "price"),
        "8": ("Character name", "characters")
    }

    while True:

        print("\nWELCOME TO BOOK WISE")
        print("Please select a category for your book search:\n")

        for number, (label, field) in search_options.items():
            print(f"{number}. {label}")

        print("9. Advanced search")
        print("10. Similar books")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        # Exit application
        if choice == "0":
            print("Thank you for using Book Wise.")
            break

        # Advanced search
        elif choice == "9":
            matches = advanced_search(
                match_filter,
                range_filter
            )

        # Similarity discovery
        elif choice == "10":

            book_id = input("Enter a book ID: ").strip()

            if not book_id:
                continue

            matches = similarity.recommend(book_id)

        # Individual search filters
        elif choice in search_options:

            label, field = search_options[choice]

            # Page count filtering
            if field == "pages":

                page_choice, bounds = choose_page_range()

                if page_choice == "0":
                    break

                if page_choice == "5":
                    continue

                minimum, maximum = bounds

                matches = range_filter.search(
                    field,
                    minimum,
                    maximum
                )

            # Other numerical range filters
            elif field in ("publication_year", "rating", "price"):

                bounds = choose_numeric_range(field)

                if bounds is None:
                    continue

                minimum, maximum = bounds

                matches = range_filter.search(
                    field,
                    minimum,
                    maximum
                )

            # Exact-match filtering
            else:

                print(f"\n{label.upper()} SEARCH")

                value = input(
                    f"Enter {label.lower()}, or press Enter to go back: "
                ).strip()

                if not value:
                    continue

                matches = match_filter.search(field, value)

        else:
            print("Please choose a valid option.")
            continue

        display_results(matches)


if __name__ == "__main__":
    main()
