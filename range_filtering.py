class RangeFiltering:
    """
    Manages numerical range filtering for the Book Wise application.

    Allows books to be searched by page count, rating,
    publication year and price using sorted indexes.

    Provides a linear search method for page-count filtering
    and an optimised search method using binary search.

    Uses merge sort to arrange books in ascending order
    according to their numerical values.

    Uses binary search to find the starting and ending
    positions of books within a selected numerical range.

    Excludes books with missing values from the corresponding
    numerical indexes.

    Provides both linear search and binary search for
    page-count filtering, allowing their results and
    execution times to be compared during testing.
    """

    def __init__(self, books):
        """
        Initialises the numerical range filtering component.

        Stores the collection of books that will be used
        for searching and sorting.

        Creates an empty dictionary to store the sorted
        lists of books for each numerical field.

        The dictionary remains empty until the build_indexes
        method is called.

        Args:
            books: A list of Book objects available for filtering.
        """

        self.books = books
        self.indexes = {}

    def linear_search(self, field, minimum, maximum):
        """
        Finds books within a selected page-count range
        using a linear search algorithm.

        Checks each book individually and retrieves its page count.

        Skips books with missing page counts and books whose
        page counts fall outside the selected range.

        Includes books whose page counts are equal to the
        minimum or maximum values.

        If the minimum is None, no lower limit is applied.
        If the maximum is None, no upper limit is applied.

        Currently supports page-count filtering only.

        Args:
            field: The book attribute to search. Currently,
                only pages is supported.
            minimum: The minimum permitted page count.
            maximum: The maximum permitted page count.

        Returns:
            A list of matching Book objects in their original order.
            An empty list if no matching books are found or
            the selected field is unsupported.
        """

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
        """
        Finds books within a selected numerical range using
        a sorted index and binary search.

        Checks whether a sorted index exists for the selected
        numerical field.

        Retrieves the corresponding sorted list of books and
        calls the binary_search_bounds method to find the
        starting and ending positions of the matching books.

        Uses list slicing to retrieve only the books within
        the selected range instead of checking every book
        in the collection.

        Includes books whose values are equal to the minimum
        or maximum values.

        Requires the build_indexes method to be called before
        performing a search.

        Args:
            field: The numerical book attribute to search.
                Supported fields are pages, rating,
                publication_year and price.
            minimum: The minimum permitted value.
                None means there is no lower limit.
            maximum: The maximum permitted value.
                None means there is no upper limit.

        Returns:
            A list of matching Book objects in ascending order
            according to the selected numerical field.
            An empty list if no matches are found or the
            selected index does not exist.
        """

        if field not in self.indexes:
            return []

        books = self.indexes[field]
        start, end = self.binary_search_bounds(books, field, minimum, maximum)

        return books[start:end]

    def merge_sort(self, books, field):
        """
        Sorts a list of books in ascending order according
        to the selected numerical field using merge sort.

        Returns a copy of the list if it contains zero or
        one book, because no further sorting is required.

        Divides the list into two smaller lists and repeatedly
        calls the merge_sort method on each half until each
        list contains no more than one book.

        Uses the _merge method to combine the sorted halves
        into a single sorted list.

        Preserves the original order of books with equal
        numerical values.

        Does not modify the original list of books.

        Args:
            books: A list of Book objects with available
                numerical values for the selected field.
            field: The numerical book attribute used for sorting.

        Returns:
            A new list of Book objects sorted in ascending order
            according to the selected numerical field.
        """
        if len(books) <= 1:
            return books[:]

        middle = len(books) // 2
        left_sorted = self.merge_sort(books[:middle], field)
        right_sorted = self.merge_sort(books[middle:], field)

        return self._merge(left_sorted, right_sorted, field)

    def _merge(self, left, right, field):
        """
        Combines two sorted lists of books into one sorted list.

        Uses two index variables to track the current position
        in the left and right lists.

        Compares the numerical values of the current book
        from each list and adds the book with the smaller
        value to the merged list.

        Moves the corresponding index to the next book
        after adding a book to the merged list.

        If both values are equal, adds the book from the
        left list first to preserve the original order
        of books with equal values.

        Once one list has been fully processed, adds all
        remaining books from the other list.

        Used as a helper method by the merge_sort method.

        Args:
            left: The first sorted list of Book objects.
            right: The second sorted list of Book objects.
            field: The numerical book attribute used for comparison.

        Returns:
            A single list of Book objects sorted in ascending order
            according to the selected numerical field.
        """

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
        """
        Creates sorted lists of books to make numerical
        range searches faster.

        Creates an index for each of the four numerical fields:
        pages, rating, publication_year and price.

        Loops through the book collection separately for
        each numerical field.

        Only includes books that have an available value
        for the selected field, excluding values stored as None.

        Uses the merge_sort method to sort the collected
        books in ascending order.

        Stores each sorted list in the indexes dictionary,
        using the numerical field name as its key.

        Rebuilds all numerical indexes each time the method
        is called.

        The sorted indexes allow binary search to be used
        without sorting the books again for every search.

        Returns:
            None. Updates the indexes dictionary stored
            within the current object.
        """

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
        """
        Finds the starting and ending positions of books
        within a selected numerical range.

        Resets the range_checks counter to zero before
        performing the binary searches.

        Initially sets the starting position to zero and
        the ending position to the length of the list.

        If a minimum value is provided, uses the _find_boundary
        method to find the first book whose value is greater
        than or equal to the minimum.

        If a maximum value is provided, uses the _find_boundary
        method to find the first position whose value is
        greater than the maximum.

        This ensures that books with values equal to the
        minimum or maximum are included in the results.

        If either limit is None, the corresponding starting
        or ending position remains unchanged.

        Args:
            books: A list of Book objects already sorted
                by the selected numerical field.
            field: The numerical book attribute to search.
            minimum: The minimum permitted numerical value.
            maximum: The maximum permitted numerical value.

        Returns:
            A tuple containing the starting position and
            the ending position of the matching range.
            The starting position is included, while the
            ending position is excluded when slicing the list.
        """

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
        """
        Uses binary search to find a boundary position
        within a sorted list of books.

        Sets the low and high positions to the beginning
        and end of the list.

        Calculates the middle position and compares the
        book's numerical value with the target value.

        Reduces the search area by moving either the low
        or high position after each comparison.

        Increases the range_checks counter each time a
        book's numerical value is examined.

        The after_equal parameter controls which boundary
        the method searches for:

            False: Finds the first position whose value is
                greater than or equal to the target.

            True: Finds the first position whose value is
                strictly greater than the target.

        Continues searching until the low position becomes
        greater than the high position.

        Used by the binary_search_bounds method to find
        the starting and ending positions of a numerical range.

        Args:
            books: A list of Book objects already sorted
                by the selected numerical field.
            field: The numerical book attribute to compare.
            target: The numerical value used to find the boundary.
            after_equal: A Boolean value that determines whether
                the boundary is found before or after values
                equal to the target.

        Returns:
            An integer representing the boundary position
            within the sorted list. May return the length
            of the list if no qualifying position exists.
        """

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
