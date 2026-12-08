import csv
from book import Book


class DataLoader:
    """
    Manages the loading and validation of book records from a CSV file.

    Separates file handling and data preparation from the main
    application to keep the code organised and easier to maintain.

    Checks that the CSV file contains the required column headers
    and converts individual CSV records into Book objects.

    Prevents invalid records and duplicate book identifiers from
    being added to the collection.

    Supports loading either the complete dataset or a limited
    number of valid and unique books for testing and performance
    evaluation.

    Provides statistics on rejected records and duplicate book
    identifiers during the loading process.
    """

    def load_books(self, filename, limit=None):
        """
        Loads, validates and converts CSV records into Book objects.

        Opens the CSV file using UTF-8 encoding with BOM support
        and reads each record as a dictionary, using the column
        headers as keys to access individual book attributes.

        Checks that the CSV file contains all required column headers
        before processing any book records.

        Converts each CSV record into a Book object and uses the
        is_valid method to check whether the mandatory book ID
        and title are available.

        Uses a dictionary to store previously loaded book identifiers
        and prevent duplicate books from entering the collection.

        Adds only valid books with unique identifiers to the list.
        Counts rejected records and duplicate identifiers separately.

        Continues loading books until the specified limit is reached
        or there are no further records in the CSV file.

        Displays the total number of rejected records and duplicate
        identifiers after the loading process finishes.

        Handles missing files and missing CSV headers by displaying
        an error message and returning an empty list.

        Args:
            filename: The name or path of the CSV dataset.
            limit: The optional maximum number of valid and unique
                books to load. If None, the complete dataset is
                processed.

        Returns:
            A list containing valid and unique Book objects.
            An empty list if the file cannot be found, required
            column headers are missing or no valid books are loaded.
        """
        books = []

        rejected_books = 0

        book_ids = {}
        duplicate_ids = 0

        # Open the CSV file using UTF-8 encoding.
        # Automatically remove the Byte Order Mark (BOM), if present,
        # to prevent it from affecting the first column header.
        # The context manager automatically closes the file
        # when the loading process finishes.
        try:
            with open(filename, encoding="utf-8-sig",
                      newline="") as file:

                # Read each CSV record as a dictionary, using the column
                # headers as keys to access individual book attributes.
                reader = csv.DictReader(file)

                required_headers = [
                    "bookId", "title", "author", "genres",
                    "pages", "publishDate", "rating",
                    "price", "characters"
                ]

                if not reader.fieldnames:
                    print("Error: CSV file has no headers.")
                    return []

                for header in required_headers:
                    if header not in reader.fieldnames:
                        print(f"Error: Missing required header '{header}'.")
                        return []
                # Continues loading records until the specified limit
                # is reached or the CSV file contains no further records.
                while limit is None or len(books) < limit:
                    row = next(reader, None)

                    if row is None:
                        break

                    # Converts the current CSV dictionary into a Book object
                    # adds it to the collection of loaded books.
                    book = Book(row)
                    if book.is_valid():
                        if book.book_id not in book_ids:
                            book_ids[book.book_id] = True
                            books.append(book)
                        else:
                            duplicate_ids += 1

                    else:
                        rejected_books += 1

            print("Rejected book records:", rejected_books)
            print("Duplicate book IDs", duplicate_ids)
            return books

        except FileNotFoundError:
            print(f"Error: File '{filename}' does not exist.")
            return []
