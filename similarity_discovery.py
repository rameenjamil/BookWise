class SimilarityDiscovery:
    """
    Manages similarity-based book recommendations for the
    Book Wise application.

    Identifies books with page counts closest to the page
    count of a selected book.

    Provides two approaches for finding similar books:

        Brute-force search:
            Examines the entire book collection to identify
            suitable candidates.

        Optimised search:
            Uses binary search and a sorted page-count index
            to identify nearby books without examining the
            entire collection in most cases.

    Both approaches use the TopK component to select and
    order the closest matching books.

    Excludes the selected book itself and books with
    missing page counts from the recommendations.

    Tracks the number of books examined, allowing the
    correctness and performance of both approaches to
    be compared during testing.
    """

    def __init__(self, books, match_filtering,
                 range_filtering, top_k):
        """
        Initialises the similarity-based recommendation component.

        Stores the book collection and the filtering components
        required to find and recommend similar books.

        Uses the match_filtering component to retrieve individual
        books by their unique identifiers.

        Uses the range_filtering component to access the sorted
        page-count index and perform binary search.

        Uses the top_k component to select and order the closest
        matching books based on their page-count differences.

        Initialises the books_examined counter to zero to track
        the amount of searching performed.

        Args:
            books: A list of available Book objects.
            match_filtering: The component used to find books
                by their unique identifiers.
            range_filtering: The component used to access
                sorted numerical indexes and perform binary search.
            top_k: The component used to select the closest
                matching books.
        """
        self.books = books
        self.match_filtering = match_filtering
        self.range_filtering = range_filtering
        self.top_k = top_k
        self.books_examined = 0

    def brute_force(self, book_id, k=10):
        """
        Finds similar books by examining the entire book collection.

        Resets the books_examined counter to zero before searching.

        Uses the match_filtering component to retrieve the
        selected book using its unique identifier.

        Returns an empty list if the selected book cannot be
        found, its page count is missing or k is zero or negative.

        Loops through every book in the collection and increases
        the books_examined counter for each book examined.

        Adds books with available page counts to the candidate
        list, excluding the selected book itself.

        Passes the candidate list, the selected book's page count
        and k to the TopK component to select and order the
        closest matching books.

        Args:
            book_id: The unique identifier of the selected book.
            k: The maximum number of similar books to return.
                Defaults to 10.

        Returns:
            A list of up to k similar Book objects, ordered
            from the closest to the furthest page-count match.
            An empty list if the selected book is invalid,
            k is zero or negative, or no suitable books exist.
        """

        self.books_examined = 0

        target = self.match_filtering.find_by_id(book_id)

        if target is None or target.pages is None or k <= 0:
            return []

        candidates = []

        for book in self.books:
            self.books_examined += 1

            if book.book_id != target.book_id and book.pages is not None:
                candidates.append(book)

        return self.top_k.select(candidates, target.pages, k)

    def find_candidates(self, target, k):
        """
        Finds nearby books using the sorted page-count index.

        Returns an empty list if k is zero or negative.

        Retrieves the sorted list of books from the
        page-count index.

        Uses binary search to find the first position where
        the page count is greater than or equal to the
        selected book's page count.

        Adds the number of binary search comparisons to
        the books_examined counter.

        Creates two positions to examine books on both
        sides of the starting position.

        Compares the page-count differences of the books
        on the left and right sides and selects the closer
        book. If both differences are equal, selects the
        book on the left.

        Moves the corresponding position to the next book
        and increases the books_examined counter.

        Excludes the selected book itself from the candidates.

        Once k candidates have been collected, stores the
        page-count difference of the last candidate as
        the cutoff value.

        Continues collecting books with the same difference
        as the cutoff value so that books with equal
        differences can be ranked correctly by TopK.

        Stops searching when a book's difference exceeds
        the cutoff value or all available books have
        been examined.

        Args:
            target: The selected Book object with a valid
                page count.
            k: The required number of similar books.

        Returns:
            A list of nearby Book objects to be processed
            by the TopK component.

            The list may contain more than k books if
            several books have the same page-count difference
            at the cutoff value.
        """

        if k <= 0:
            return []

        books = self.range_filtering.indexes["pages"]
        start, _ = self.range_filtering.binary_search_bounds(
            books, "pages", target.pages, None)
        self.books_examined += self.range_filtering.range_checks
        left = start - 1
        right = start
        candidates = []
        cutoff = None

        while left >= 0 or right < len(books):
            # Pick the closer book from either side of the boundary.
            if right == len(books) or (
                left >= 0
                and target.pages - books[left].pages
                <= books[right].pages - target.pages
            ):
                book = books[left]
                left -= 1
            else:
                book = books[right]
                right += 1

            self.books_examined += 1
            difference = abs(book.pages - target.pages)

            if cutoff is not None and difference > cutoff:
                break

            if book.book_id == target.book_id:
                continue

            candidates.append(book)

            # Keep ties at the cutoff so TopK can rank them consistently.
            if len(candidates) == k:
                cutoff = difference

        return candidates

    def recommend(self, book_id, k=10):
        """
        Recommends similar books using the optimised
        nearest-neighbour search approach.

        Resets the books_examined counter to zero before searching.

        Uses the match_filtering component to retrieve the
        selected book using its unique identifier.

        Returns an empty list if the selected book cannot be
        found, its page count is missing or k is zero or negative.

        Calls the find_candidates method to identify nearby
        books using binary search and the sorted page-count index.

        Passes the candidates, the selected book's page count
        and k to the TopK component.

        The TopK component selects and orders the closest
        matching books, including the correct handling of
        equal page-count differences.

        Requires the book identifier index and sorted page-count
        index to be built before performing recommendations.

        Args:
            book_id: The unique identifier of the selected book.
            k: The maximum number of similar books to return.
                Defaults to 10.

        Returns:
            A list of up to k similar Book objects, ordered
            from the closest to the furthest page-count match.
            An empty list if the selected book is invalid,
            k is zero or negative, or no suitable books exist.
        """

        self.books_examined = 0
        target = self.match_filtering.find_by_id(book_id)

        if target is None or target.pages is None or k <= 0:
            return []

        candidates = self.find_candidates(target, k)
        return self.top_k.select(candidates, target.pages, k)
