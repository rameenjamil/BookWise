import csv
from book import Book


class DataLoader:
    """
    Manage the loading of book records from CSV files.

    Separates file handling from the main application and
    converts individual CSV records into Book objects.
    """

    def load_books(self, filename, limit=None):
        """
        Read book records from a CSV file and create Book objects.

        Args:
        filename: Path to the CSV dataset.
        limit: Optional maximum number of records to load.
            If None, the complete dataset is loaded.

        Returns:
        A list containing the loaded Book objects.
        """
        books = []

        rejected_books = 0

        book_ids = {}
        duplicate_ids = 0

        #  Open the CSV file using UTF-8 encoding
        #  The context manager automatically closes the file
        #  when the loading process finishes.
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
                # Continue loading records until the specified limit
                # is reached or the CSV file contains no further records.
                while limit is None or len(books) < limit:
                    row = next(reader, None)

                    if row is None:
                        break
                    # Convert the current CSV dictionary into a Book object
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
