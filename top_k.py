class TopK:
    """
    Provide the structure for selecting the most relevant
    books from a collection of recommendation candidates.

    Candidates will be evaluated according to the difference
    between their page count and the target book's page count.

    The intended default is to return the ten closest books.
    """

    def select(self, candidates, target_pages, k=10):
        """Return up to k books, closest first."""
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
