class TopK:
    """
    Selects books with page counts closest to the selected book.

    Uses merge sort to arrange candidates according to their
    page-count differences and returns the first k books.
    """

    def select(self, candidates, target_pages, k=10):
        """
        Selects up to k books with the closest page counts.

        Calculates the absolute page-count difference for
        each candidate and creates a comparison key.

        Uses merge sort to arrange candidates by difference,
        page count and book ID.

        Args:
            candidates: A collection of candidate Book objects.
            target_pages: The selected book's page count.
            k: The maximum number of recommendations.
                Defaults to 10.

        Returns:
            A list of up to k closest Book objects.
        """
        if k <= 0:
            return []

        best = []

        # Calculates the page-count difference for each candidate.
        for book in candidates:
            difference = abs(book.pages - target_pages)
            key = (difference, book.pages, book.book_id)

            best.append((key, book))

        # Sorts candidates using merge sort.
        best = self.merge_sort(best)

        # Returns the first k books without their comparison keys.
        return [book for key, book in best[:k]]

    def merge_sort(self, books):
        """
        Sorts candidate books according to their comparison keys.

        Divides the list into smaller lists until each list
        contains no more than one item.

        Combines the sorted lists using the _merge method.

        Args:
            books: A list containing comparison keys and Book objects.

        Returns:
            A new list sorted in ascending order.
        """
        if len(books) <= 1:
            return books[:]

        middle = len(books) // 2

        left_sorted = self.merge_sort(books[:middle])
        right_sorted = self.merge_sort(books[middle:])

        return self._merge(left_sorted, right_sorted)

    def _merge(self, left, right):
        """
        Combines two sorted lists into one sorted list.

        Compares the keys of the current items from both lists
        and adds the item with the smaller key first.

        Adds any remaining items after one list has been
        completely processed.

        Args:
            left: The first sorted list.
            right: The second sorted list.

        Returns:
            A combined list sorted by comparison key.
        """
        left_index = 0
        right_index = 0
        merged = []

        while left_index < len(left) and right_index < len(right):

            left_value = left[left_index][0]
            right_value = right[right_index][0]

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
