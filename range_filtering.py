class RangeFiltering:
    """Manage numerical range queries."""

    def __init__(self, books):
        self.books = books

    def baseline_search(self, field, minimum, maximum):
        # TODO 08: Provide a brute-force reference implementation.
        # Return all books within the inclusive numerical range.
        # None represents an unrestricted boundary; exclude missing values.
        pass

    def prepare_field(self, field):
        # TODO 09: If necessary, prepare the data for a numerical field
        # so that queries can be answered efficiently.
        # Adapt or omit this helper to suit the chosen design.
        pass

    def prepare_search(self):
        # TODO 10: Complete any preparation required for queries on
        # pages, rating, publication year and price.
        # Avoid unnecessary repeated preparation between queries.
        pass

    def find_matches(self, field, minimum, maximum):
        # TODO 11: Identify books that satisfy the requested range.
        # Handle inclusive boundaries, repeated values and open bounds.
        # Adapt or omit this helper to suit the chosen design.
        pass

    def search(self, field, minimum, maximum):
        # TODO 12: Return all matching Book objects using the chosen
        # approach. Aim to improve efficiency relative to the baseline.
        # Return an empty list when no books match.
        pass
