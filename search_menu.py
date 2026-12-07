"""Handle the search actions selected from the Book Wise menu."""

from time import monotonic

from display import MAGENTA, RESET, display_results, print_error
from search_input import choose_book_for_similarity, choose_numeric_range


def combined_search(match_filter, range_filter, search_options):
    """Return books that satisfy every selected filter."""
    matches = None
    numeric_fields = ("pages", "publication_year", "rating", "price")
    choice = ""

    while choice != "0":
        print("\nADVANCED SEARCH")
        for number, (label, field) in search_options.items():
            print(f"{number}. Add {label.lower()} filter")
        print("0. Finish and show results")

        choice = input("Choose a filter: ").strip()

        if choice == "0":
            break

        if choice not in search_options:
            print_error("Please choose a valid option.")
            continue

        label, field = search_options[choice]

        if field in numeric_fields:
            bounds = choose_numeric_range(field)
            if bounds is None:
                continue

            minimum, maximum = bounds
            filter_matches = range_filter.search(field, minimum, maximum)
        else:
            value = input(f"Enter {label.lower()}: ").strip()
            if not value:
                continue

            filter_matches = match_filter.search(field, value)

        if matches is None:
            matches = filter_matches
        else:
            matching_ids = {book.book_id for book in filter_matches}
            combined_matches = []

            for book in matches:
                if book.book_id in matching_ids:
                    combined_matches.append(book)

            matches = combined_matches

        print(f"{len(matches)} books match the selected filters.")

    if matches is None:
        print_error("No filters selected.")

    return matches


def run_individual_search(match_filter, range_filter, label, field):
    """Run and display a text search or a custom numerical range search."""
    if field in ("publication_year", "rating", "price"):
        bounds = choose_numeric_range(field)
        if bounds is None:
            return

        minimum, maximum = bounds
        matches = range_filter.search(field, minimum, maximum)
        display_results(matches)
        return

    print(f"\n{label.upper()} SEARCH")
    value = input(
        f"Enter {label.lower()}, or press Enter to go back: "
    ).strip()

    if not value:
        return

    start_time = monotonic()
    matches = match_filter.search(field, value)
    search_time_ms = (monotonic() - start_time) * 1000

    display_results(matches)
    print(f"{MAGENTA}Search time: {search_time_ms:.4f} ms{RESET}")


def run_similarity_search(match_filter, similarity):
    """Let the user find related books by author or page count."""
    selected_book = choose_book_for_similarity(match_filter)

    if selected_book is None:
        return

    print(f"\nSelected book: {selected_book.title} - {selected_book.author}")
    print("1. More books by this author")
    print("2. Books with a similar page count")
    print("0. Back to main menu")

    choice = input("Choose an option: ").strip()

    if choice == "0":
        return

    if choice == "1":
        if selected_book.author.strip().lower() in ("", "unknown"):
            print_error("The author is unknown for this book.")
            return

        author_matches = match_filter.search("author", selected_book.author)
        matches = []

        for book in author_matches:
            if book.book_id != selected_book.book_id:
                matches.append(book)

    elif choice == "2":
        if selected_book.pages is None:
            print_error("This book has no page count for comparison.")
            return

        matches = similarity.recommend(selected_book.book_id)

    else:
        print_error("Please choose a valid option.")
        return

    display_results(matches)
