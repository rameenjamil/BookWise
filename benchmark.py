"""
Evaluates the correctness and performance of the searching
and recommendation algorithms used in Book Wise.

Compares linear search with dictionary-based searching
for exact-match filtering.

Compares linear search with binary search for page-count
range filtering.

Compares brute-force searching with optimised
nearest-neighbour searching for similar book recommendations.

Checks that the compared algorithms return the same
matching books before measuring their execution times.

Runs each algorithm 20 times and calculates the average
execution time in milliseconds.

Reports the number of records examined and the additional
memory required to store the relevant indexes.

Loads the dataset and builds the indexes before measuring
search times, ensuring that data preparation is not
included in the timing measurements.
"""

import timeit
from sys import getsizeof
from data_loader import DataLoader
from match_filtering import MatchFiltering
from range_filtering import RangeFiltering
from similarity_discovery import SimilarityDiscovery
from top_k import TopK


def benchmark_filter(label, linear_search, indexed_search):
    """
    Compares the correctness and execution time of linear
    search and indexed search.

    Runs both search functions once to retrieve their results.

    Creates two sets containing the unique book IDs returned
    by each search function.

    Compares the number of matching books and their book IDs
    to check whether both searches return the same books,
    regardless of their order.

    Displays an error message and stops the comparison
    if the search results are different.

    Uses the timeit function to execute each search
    20 times.

    Converts the total execution time from seconds into
    milliseconds and divides it by the number of runs
    to calculate the average time per search.

    Displays the number of matching books and the average
    execution time of each search algorithm.

    Args:
        label: A descriptive heading identifying the
            search being compared.
        linear_search: The function that performs
            the linear search.
        indexed_search: The function that performs
            the search using a previously built index.

    Returns:
        None. Displays the comparison results directly
        to the terminal.
    """
    """Checks that both searches find the same books, then time them."""
    linear_results = linear_search()
    indexed_results = indexed_search()

    linear_ids = {book.book_id for book in linear_results}
    indexed_ids = {book.book_id for book in indexed_results}

    print(f"\n{label}")

    if len(linear_results) != len(indexed_results) or linear_ids != indexed_ids:
        print("Results differ. Check the searches before comparing times.")
        return

    runs = 20
    linear_ms = timeit.timeit(linear_search, number=runs) * 1000 / runs
    indexed_ms = timeit.timeit(indexed_search, number=runs) * 1000 / runs

    print(f"Same books: {len(linear_results):,}")
    print(f"Linear:  {linear_ms:.4f} ms per query")
    print(f"Indexed: {indexed_ms:.4f} ms per query")


class Benchmark:
    """
    Compares brute-force and optimised book recommendations
    based on page-count similarity.

    Uses the same dataset and selected book for both
    recommendation approaches.

    Checks that both approaches return the same books
    in the same order before comparing their performance.

    Measures the average execution time of each approach
    over 20 runs.

    Reports the number of records examined during a
    single recommendation search.

    Also measures the additional memory required to store
    the sorted page-count list used by the optimised approach.

    Allows the correctness, search efficiency and additional
    index storage requirements of both recommendation
    approaches to be evaluated.
    """

    def compare(self, similarity, book_id):
        """
        Compares the correctness and performance of brute-force
        and optimised book recommendations.

        Runs each recommendation method once using the same
        selected book.

        Stores the number of records examined by each method
        before the shared books_examined counter is reset
        by another search.

        Checks that the brute-force search returns results
        and that both methods return the same books in
        the same order.

        Displays an error message and stops the benchmark
        if the recommendation results are empty or different.

        Uses the timeit function to execute each recommendation
        method 20 times.

        Converts the total execution time from seconds into
        milliseconds and calculates the average time per search.

        Displays the average execution time and the number
        of records examined by each recommendation approach.

        Retrieves the sorted page-count list and uses the
        getsizeof function to measure its memory size in bytes.

        Measures only the additional storage of the sorted list,
        not the memory occupied by the Book objects themselves
        or the complete application.

        The brute-force approach does not require this sorted
        page-count index.

        Args:
            similarity: The SimilarityDiscovery object containing
                the brute-force and optimised recommendation methods.
            book_id: The unique identifier of the selected book
                used for both recommendation searches.

        Returns:
            None. Displays the benchmark results directly
            to the terminal.
        """

        runs = 20

        # Runs each method once before timing. Saves its record count before
        # the next method resets the shared counter.
        brute_force_results = similarity.brute_force(book_id)
        brute_force_examined = similarity.books_examined

        optimised_results = similarity.recommend(book_id)
        optimised_examined = similarity.books_examined

        # Checks that both recommendation methods return the same
        # books in the same order before comparing their performance.
        if not brute_force_results or brute_force_results != optimised_results:
            print("Benchmark stopped. Check the recommendation results first.")
            return

        # Measures only the recommendation calls time. The CSV and indexes are
        # already prepared, and the results are printed after timing.
        brute_force_time = timeit.timeit(
            lambda: similarity.brute_force(book_id),
            number=runs
        )

        optimised_time = timeit.timeit(
            lambda: similarity.recommend(book_id),
            number=runs
        )

        # converts the total seconds to average milliseconds per query.
        print(f"\nAverage search time over {runs} runs")
        print(f"Brute force: {brute_force_time * 1000 / runs:.4f} ms")
        print(f"Optimised:   {optimised_time * 1000 / runs:.4f} ms")

        # shows the number of records visits counted for one query.
        print(f"Brute-force records examined: {brute_force_examined:,}")
        print(f"Optimised records examined:   {optimised_examined:,}")

        # measures the sorted list that holds references to existing books.
        page_index = similarity.range_filtering.indexes["pages"]
        page_index_bytes = getsizeof(page_index)

        print("\nExtra page-count index storage (list only)")
        print("Brute force: 0 bytes required for this index")
        print(f"Optimised:   {page_index_bytes:,} bytes")


# Runs the benchmarks only when this file is executed directly.
# Loads the dataset and prepares the required indexes before
# comparing the correctness, execution time, records examined
# and additional index storage of the different algorithms.
if __name__ == "__main__":
    books = DataLoader().load_books("best_books.csv")

    # prepares the book ID lookup and sorted numerical indexes before timing
    match_filter = MatchFiltering(books)
    range_filter = RangeFiltering(books)

    match_filter.build_index()
    range_filter.build_indexes()
    benchmark_filter(
        "Genre search: Horror",
        lambda: match_filter.linear_search("genres", "horror"),
        lambda: match_filter.search("genres", "horror")
    )

    genre_index = match_filter.indexes["genres"]
    genre_bytes = getsizeof(genre_index)

    for matching_books in genre_index.values():
        genre_bytes += getsizeof(matching_books)

    print(f"Linear records visited:  {len(books):,}")
    print("Indexed records scanned: 0 (dictionary lookup)")
    print(f"Extra genre index storage: {genre_bytes:,} bytes")

    benchmark_filter(
        "Page count search: 51–100 pages",
        lambda: range_filter.linear_search("pages", 51, 100),
        lambda: range_filter.search("pages", 51, 100)
    )

    print(f"Linear records visited: {len(books):,}")
    print(f"Binary-search probes:   {range_filter.range_checks:,}")
    print(
        f'Extra page-count index storage: '
        f'{getsizeof(range_filter.indexes["pages"]):,} bytes'
    )

    page_index = range_filter.indexes["pages"]

    if page_index:
        similarity = SimilarityDiscovery(
            books, match_filter, range_filter, TopK()
        )

        # Use a book from the middle of the index for this comparison.
        # both recommendation methods use this same book.
        test_book = page_index[len(page_index) // 2]

        print(f"\nBenchmark book: {test_book.title} ({test_book.pages} pages)")
        Benchmark().compare(similarity, test_book.book_id)
    else:
        print("The dataset has no books with a known page count.")
