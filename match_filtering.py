class MatchFiltering:
    """Manage exact-match book queries."""

    def __init__(self, books):
        self.books = books

    def baseline_search(self, field, value):
        # TODO 04: Provide a brute-force reference implementation for
        # exact-match queries. Return all matching Book objects.
        # Handle missing values and multi-valued attributes.
        pass

    def prepare_search(self):
        # TODO 05: Perform any preparation needed by the chosen approach.
        # Preserve all books that share the same searchable value.
        # This method may be adapted or omitted if unnecessary.
        pass

    def search(self, field, value):
        # TODO 06: Return all books satisfying the exact-match query.
        # Improve efficiency relative to the baseline and return an
        # empty list when no books match. Define consistent match rules.
        pass

    def find_by_id(self, book_id):
        # TODO 07: Return the book with the requested ID, or None
        # if it does not exist. Consider efficiency of repeated lookups.
        pass
