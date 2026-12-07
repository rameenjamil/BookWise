class SimilarityDiscovery:
    """
    Provide the structure for similarity-based book recommendations.

    The intended recommendation mechanism identifies books
    with page counts closest to a selected book.

    Brute-force and optimised nearest-neighbour approaches
    will be implemented and compared.
    """

    def __init__(self, books, match_filtering,
                 range_filtering, top_k):
        """
        Initialise the recommendation component.

        Args:
        books: Collection of available Book objects.
        match_filtering: Component for exact-match and ID lookup.
        range_filtering: Component for numerical search indexes.
        top_k: Component for selecting the closest candidates.
        """
        self.books = books
        self.match_filtering = match_filtering
        self.range_filtering = range_filtering
        self.top_k = top_k
        self.books_examined = 0

    def brute_force(self, book_id, k=10):
        """Check the full collection for books with similar page counts."""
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
        """Read nearby books from the sorted page-count index."""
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
        """Use the sorted page index to recommend similar books."""
        self.books_examined = 0
        target = self.match_filtering.find_by_id(book_id)

        if target is None or target.pages is None or k <= 0:
            return []

        candidates = self.find_candidates(target, k)
        return self.top_k.select(candidates, target.pages, k)
