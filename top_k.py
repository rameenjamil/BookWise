class TopK:
    """
    Selects the most similar books from a collection of
    recommendation candidates based on their page counts.

    Measures similarity by calculating the absolute difference
    between each candidate's page count and the target page count.

    Maintains a limited list of the closest matching books
    in ascending order of page-count difference.

    When two books have the same difference, compares their
    page counts and then their book IDs to determine their order.

    Avoids sorting the entire collection of candidates by
    maintaining only the required number of matching books.

    Returns up to ten similar books by default, although
    a different number can be specified.
    """

    def select(self, candidates, target_pages, k=10):
        """
        Selects up to k books whose page counts are closest
        to the target page count.

        Returns an empty list if k is zero or negative.

        Loops through each candidate book and calculates the
        absolute difference between its page count and the
        target page count.

        Creates a comparison key containing the page-count
        difference, the book's page count and its unique book ID.

        Uses this key to determine the correct position of
        the candidate within the list of best matching books.

        If two books have the same page-count difference,
        the book with fewer pages is placed first. If their
        page counts are also equal, their book IDs are compared.

        Only inserts a candidate if its position is within
        the required number of results.

        If the list contains more than k books after an
        insertion, removes the last book from the list.

        Continues until all candidate books have been examined.

        Returns only the Book objects, without their comparison
        keys, in order from the closest to the furthest match.

        Args:
            candidates: A collection of Book objects with valid
                page counts.
            target_pages: The page count used to measure similarity.
            k: The maximum number of books to return.
                Defaults to 10.

        Returns:
            A list containing up to k Book objects, ordered
            by their similarity to the target page count.
            An empty list if there are no candidates or
            k is zero or negative.
        """
        if k <= 0:
            return []

        best = []

        for book in candidates:
            difference = abs(book.pages - target_pages)
            key = (difference, book.pages, book.book_id)
            position = 0

            # Compare by difference, then page count, then book ID.
            while position < len(best) and best[position][0] <= key:
                position += 1

            if position < k:
                best.insert(position, (key, book))

                if len(best) > k:
                    best.pop()

        return [book for key, book in best]
