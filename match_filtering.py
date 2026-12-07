class MatchFiltering:
    """
    Provide the structure for exact-match book filtering.

    Planned functionality includes brute-force linear searching
    and optimised dictionary-based lookup for book attributes
    such as title, author, genre and character name.

    Both approaches will be evaluated for correctness,
    execution time and memory efficiency.
    """

    def __init__(self, books):
        """
        Initialise the exact-match filtering component.

        Args:
        books: A list of Book objects available for searching.
        """

        self.books = books
        self.indexes = {}
        self.books_by_id = {}

    def linear_search(self, field, value):
        """
        Return all books with an exact match in the selected field.

        Ignore differences in capitalisation and surrounding spaces.
        """
        matches = []
        search_value = value.strip().lower()

        if not search_value:
            return matches

        for book in self.books:
            if field == "title":
                book_values = [book.title]
            elif field == "author":
                book_values = [book.author]
            elif field == "genres":
                book_values = book.genres
            elif field == "characters":
                book_values = book.characters
            else:
                return matches

            for book_value in book_values:
                if book_value.strip().lower() == search_value:
                    matches.append(book)
                    break

        return matches

    def build_index(self):
        """Build an exact-match dictionary for each searchable field."""
        self.indexes = {
            "title": {},
            "author": {},
            "genres": {},
            "characters": {}
        }
        self.books_by_id = {}

        for book in self.books:
            self.books_by_id[book.book_id.strip()] = book

        for book in self.books:
            fields = {
                "title": [book.title],
                "author": [book.author],
                "genres": book.genres,
                "characters": book.characters
            }

            for field, values in fields.items():
                field_index = self.indexes[field]
                seen_values = set()

                for value in values:
                    key = value.strip().lower()

                    # Skip blank values and repeated entries for this book.
                    if not key or key in seen_values:
                        continue

                    seen_values.add(key)

                    if key not in field_index:
                        field_index[key] = []

                    field_index[key].append(book)

    def search(self, field, value):
        """Return all books that match the selected field and value."""
        if field not in self.indexes:
            return []

        key = value.strip().lower()
        return self.indexes[field].get(key, [])

    def find_by_id(self, book_id):
        """Return the book with this ID, or None if it is missing."""
        return self.books_by_id.get(book_id.strip())
