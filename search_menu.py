"""
Manages the search options selected from the Book Wise menu.

Provides functions for individual searches, advanced
searches using multiple filters and similarity-based
book recommendations.

Uses the exact-match filtering and numerical range
filtering components to retrieve matching books.

Uses the similarity discovery component to recommend
books with similar page counts.

Measures search execution times in milliseconds and
displays the results to the user.

Separates search management from user input, searching
algorithms and result formatting to keep the application
organised and easier to maintain.
"""

from time import monotonic
from display import MAGENTA, RESET, RED, display_results, print_error
from search_input import choose_book_for_similarity, choose_numeric_range


def combined_search(match_filter, range_filter, search_options):
    """
    Allows the user to search for books using multiple filters.

    Displays the advanced search menu and allows the user
    to select filters one at a time.

    Checks whether the selected filter requires a text
    value or a numerical range.

    Uses the numerical range filtering component for page
    count, publication year, rating and price searches.

    Uses the exact-match filtering component for title,
    author, genre and character searches.

    Stores the results of the first valid filter directly
    in the matches list.

    For each additional filter, creates a set containing
    the book IDs of the new matching books.

    Compares these IDs with the previous results and keeps
    only books that satisfy all selected filters.

    Displays the number of matching books after each
    successfully applied filter.

    Measures the execution time of each search, including
    the process of combining the results, and adds it
    to the total search time.

    Allows the user to continue adding filters until
    option 0 is selected.

    Displays the total search time in milliseconds when
    the user finishes selecting filters.

    Args:
        match_filter: The MatchFiltering object used to
            perform exact-match searches.
        range_filter: The RangeFiltering object used to
            perform numerical range searches.
        search_options: A dictionary containing the available
            menu options, their labels and searchable fields.

    Returns:
        A list of Book objects that satisfy all selected filters.
        An empty list if no books satisfy the selected filters.
        None if no valid filters have been applied.
    """

    matches = None
    numeric_fields = ("pages", "publication_year", "rating", "price")
    choice = ""
    # Stores the total execution time of all selected filters.
    total_search_time_ms = 0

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
            numeric_range = choose_numeric_range(field)
            if numeric_range is None:
                continue

            minimum, maximum = numeric_range

            # Starts timing the numerical range search.
            start_time = monotonic()
            filter_matches = range_filter.search(field, minimum, maximum)

        else:
            value = input(f"Enter {label.lower()}: ").strip()
            if not value:
                continue

             # Starts timing the exact-match search.
            start_time = monotonic()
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

        # Adds the execution time of the current filter and
        # the process of combining results to the total time.
        search_time_ms = (monotonic() - start_time) * 1000
        total_search_time_ms += search_time_ms

        print(f"{RED}{len(matches)} books match the selected filters.{RESET}")

    if matches is None:
        print_error("No filters selected.")

    else:
        # Displays the total execution time of all selected filters.
        print(f"{MAGENTA}Total search time: {total_search_time_ms:.4f} ms{RESET}")
    return matches


def run_individual_search(match_filter, range_filter, label, field):
    """
    Performs an individual search using the selected
    book attribute.

    Checks whether the selected field requires a numerical
    range or a text value.

    For publication year, rating and price searches,
    calls the choose_numeric_range function to collect
    and validate the minimum and maximum values.

    Uses the numerical range filtering component to
    retrieve books within the selected range.

    For text-based searches, displays the search heading
    and asks the user to enter a search value.

    Removes surrounding spaces from the entered value
    and uses the exact-match filtering component to
    retrieve matching books.

    Returns to the calling menu if the user does not
    provide a search value or a valid numerical range.

    Measures the search execution time in milliseconds
    using the monotonic function.

    Displays the matching books using the display_results
    function, followed by the measured search time.

    The measured time excludes user input and the
    displaying of search results.

    Args:
        match_filter: The MatchFiltering object used to
            perform exact-match searches.
        range_filter: The RangeFiltering object used to
            perform numerical range searches.
        label: The user-friendly name of the selected
            search option.
        field: The book attribute used for searching.

    Returns:
        None. Displays the matching books and search
        execution time directly to the user.
    """

    if field in ("publication_year", "rating", "price"):
        year_range = choose_numeric_range(field)
        if year_range is None:
            return

        minimum, maximum = year_range

        # Measures the execution time of the numerical range search
        start_time = monotonic()
        matches = range_filter.search(field, minimum, maximum)
        search_time_ms = (monotonic() - start_time) * 1000

        display_results(matches)
        print(f"{MAGENTA}Search time: {search_time_ms:.4f} ms{RESET}")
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
    """
    Allows the user to find books related to a selected book.

    Calls the choose_book_for_similarity function to allow
    the user to search for and select a book.

    Returns to the calling menu if no book is selected.

    Displays the selected book's title and author and
    provides two recommendation options:

        1. More books by the same author.
        2. Books with a similar page count.

    For author-based recommendations, checks whether
    the selected book has a known author.

    Uses the exact-match filtering component to find
    other books written by the same author.

    Excludes the selected book from the results by
    comparing unique book identifiers.

    For page-count recommendations, checks whether the
    selected book has an available page count.

    Uses the similarity discovery component to recommend
    books with the closest page counts.

    Displays an error message if the required book
    information is missing or an invalid menu option
    is selected.

    Allows the user to return to the main menu by
    selecting option 0.

    Measures the execution time of the selected search
    in milliseconds using the monotonic function.

    Displays the matching books using the display_results
    function, followed by the measured search time.

    Args:
        match_filter: The MatchFiltering object used to
            find books by title and author.
        similarity: The SimilarityDiscovery object used
            to recommend books with similar page counts.

    Returns:
        None. Displays the recommendations and search
        execution time directly to the user.
    """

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

        # Starts timing the author-based search.
        start_time = monotonic()

        author_matches = match_filter.search("author", selected_book.author)
        matches = []

        for book in author_matches:
            if book.book_id != selected_book.book_id:
                matches.append(book)

    elif choice == "2":
        if selected_book.pages is None:
            print_error("This book has no page count for comparison.")
            return

        # Starts timing the page-count similarity search.
        start_time = monotonic()

        matches = similarity.recommend(selected_book.book_id)

    else:
        print_error("Please choose a valid option.")
        return

    # Calculates the execution time of the selected search.
    search_time_ms = (monotonic() - start_time) * 1000

    display_results(matches)
    print(f"{MAGENTA}Search time: {search_time_ms:.4f} ms{RESET}")
