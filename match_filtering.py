class MatchFiltering:
    """
    Manages exact-match filtering for the Book Wise application.

    Provides two approaches for finding books by title, author,
    genre and character name:

    Linear search:
    Examines books individually to find matching values.

    Dictionary-based search:
    Uses pre-built dictionary indexes to retrieve matching
    books without scanning the entire book collection.

    Both approaches ignore differences in capitalisation and
    surrounding spaces when comparing searchable values.

    Also provides a separate dictionary index for retrieving
    individual books using their unique book identifiers.

    Allows the two searching approaches to be compared for
    correctness and execution time.
    """

    def __init__(self, books):
        """
        Initialises the exact-match filtering component.

        Stores the collection of Book objects that will be used
        for linear searching and dictionary-based searching.

        Creates an empty dictionary for storing searchable field
        indexes and a separate empty dictionary for storing books
        by their unique identifiers.

        The dictionaries remain empty until the build_index
        method is called.

        Args:
            books: A list of Book objects available for searching.
        """

        self.books = books
        self.indexes = {}
        self.books_by_id = {}

    def linear_search(self, field, value):
        """
        Finds all books that exactly match the selected field
        and search value using a linear search algorithm.

        Removes surrounding spaces and converts the search value
        to lowercase to make the comparison case-insensitive.

        Returns an empty list immediately if the search value
        is empty after removing surrounding spaces.

        Examines each book in the collection individually and
        retrieves the values associated with the selected field.

        Title and author are treated as lists containing a single
        value, while genres and characters may contain multiple
        values.

        Compares each relevant book value with the search value
        after removing surrounding spaces and converting it
        to lowercase.

        Adds the book to the results when an exact match is found
        and stops checking further values for that book to prevent
        the same book from being added more than once.

        Args:
            field: The book attribute to search. Supported fields
                are title, author, genres and characters.
            value: The text value to search for.

        Returns:
            A list of Book objects that exactly match the search
            value, preserving their original collection order.
            An empty list if no matches are found, the search
            value is empty or the selected field is unsupported.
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
        """
        Creates dictionary indexes to make book searches faster.

        Creates a separate dictionary for each searchable field:
        title, author, genres and characters.

        First, loops through all books and stores each book in
        the books_by_id dictionary using its unique book ID as
        the key. This allows individual books to be found directly.

        Then, loops through all books again and processes their
        titles, authors, genres and characters.

        Removes surrounding spaces and converts each value to
        lowercase to make searches case-insensitive.

        Uses a set to skip empty and repeated values, preventing
        the same book from being added more than once under
        the same key.

        Each dictionary key stores a list of books that share
        the same value. For example, the key "fiction" stores
        all books belonging to the fiction genre.

        Rebuilds the dictionaries each time the method is called.

        Returns:
            None. Updates the dictionaries stored within the object.
        """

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
