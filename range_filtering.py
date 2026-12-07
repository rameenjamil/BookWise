class RangeFiltering:
    """
    Provide the structure for numerical range-based filtering.

    Planned functionality includes searching books by page count,
    rating, publication year and price.

    Brute-force linear searching will be compared with
    an optimised approach using sorted indexes and binary search.
    """

    def __init__(self, books):
        """
        Initialise the range filtering component.

        Args:
        books: A list of Book objects available for filtering.
        """
        self.books = books
        self.indexes = {}

    def linear_search(self, field, minimum, maximum):
        """Return books whose page counts fall within the given bounds."""
        matches = []

        if field != "pages":
            return matches

        for book in self.books:
            pages = book.pages

            if pages is None:
                continue

            if minimum is not None and pages < minimum:
                continue

            if maximum is not None and pages > maximum:
                continue

            matches.append(book)

        return matches

    def search(self, field, minimum, maximum):
        """Return matching books from the selected numerical index."""
        if field not in self.indexes:
            return []

        books = self.indexes[field]
        start, end = self.binary_search_bounds(books, field, minimum, maximum)

        return books[start:end]

    def merge_sort(self, books, field):
        """Return a new list of books sorted by the selected numerical field."""
        if len(books) <= 1:
            return books[:]

        middle = len(books) // 2
        left_sorted = self.merge_sort(books[:middle], field)
        right_sorted = self.merge_sort(books[middle:], field)

        return self._merge(left_sorted, right_sorted, field)

    def _merge(self, left, right, field):
        """Combine two sorted book lists while preserving the order of ties."""
        left_index = 0
        right_index = 0
        merged = []

        while left_index < len(left) and right_index < len(right):
            left_value = getattr(left[left_index], field)
            right_value = getattr(right[right_index], field)

            if left_value <= right_value:
                merged.append(left[left_index])
                left_index += 1
            else:
                merged.append(right[right_index])
                right_index += 1

        if left_index < len(left):
            merged.extend(left[left_index:])

        if right_index < len(right):
            merged.extend(right[right_index:])

        return merged

    def build_indexes(self):
        """Build a sorted list of books for each numerical field."""
        self.indexes = {}
        fields = ("pages", "rating", "publication_year", "price")

        for field in fields:
            books_with_value = []

            for book in self.books:
                value = getattr(book, field)

                if value is not None:
                    books_with_value.append(book)

            self.indexes[field] = self.merge_sort(books_with_value, field)

    def binary_search_bounds(self, books, field, minimum, maximum):
        """Return the start and exclusive end of an inclusive range."""
        self.range_checks = 0

        start = 0
        end = len(books)

        if minimum is not None:
            start = self._find_boundary(
                books, field, minimum, after_equal=False)

        if maximum is not None:
            end = self._find_boundary(books, field, maximum, after_equal=True)

        return start, end

    def _find_boundary(self, books, field, target, after_equal):
        """Find the first position at or after the target's equal values."""
        low = 0
        high = len(books) - 1

        while low <= high:
            mid = (low + high) // 2
            value = getattr(books[mid], field)
            # after_equal if False finds the first valuegreater than or equal to the minimum
            # if True, finds the first value greater than the maximum.
            self.range_checks += 1

            if value < target or (after_equal and value == target):
                low = mid + 1
            else:
                high = mid - 1

        return low
