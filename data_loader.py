import csv
from book import Book


class DataLoader:

    def load_books(self, filename, limit=None):
        books = []

        with open(filename, encoding="utf-8-sig",
                  newline="") as file:

            reader = csv.DictReader(file)

            while limit is None or len(books) < limit:
                row = next(reader, None)

                if row is None:
                    break

                books.append(Book(row))

        # TODO 03: Validate records.
        # Handle missing files, headers and duplicate IDs.

        return books
