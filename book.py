class Book:
    """
    Represent an individual book within the Book Wise application.

    Stores relevant metadata extracted from a CSV record,
    including identification, title, author, genres, page count,
    publication date, rating, price and characters.

    Performs data parsing, numerical conversion, duplicate
    removal and basic numerical validation to prepare book
    records for searching and similarity-based recommendations.
    """

    def parse_list(self, value):
        """
        Convert a textual representation of a list into a Python list.

        Remove surrounding brackets, quotation marks, unnecessary
        spaces, empty entries and duplicate values.

        Args:
            value: A string containing comma-separated values.

        Returns:
            A cleaned list of unique strings.
        """
        clean_list = []

        if value:
            value = value.strip("[]")
            value = value.split(",")

            for item in value:
                item = item.strip()
                item = item.strip("'")

                if item and item not in clean_list:
                    clean_list.append(item)

        return clean_list

    def is_valid(self):
        """
        Check whether the book contains the mandatory fields.

        Returns:
            True if the book ID and title are available,
            otherwise False.
        """
        if not self.book_id or not self.title:
            return False
        else:
            return True

    def __init__(self, row):
        """
        Initialise a Book object using a CSV record.

        Args:
            row: A dictionary containing the metadata of one book.

        Convert numerical attributes into appropriate data types,
        extract publication years and parse genres and characters
        into lists.

        Missing or invalid numerical values are represented as None.
        Missing genre and character information is represented
        using empty lists.
        """
        # Clean mandatory identification fields and handle missing values.
        self.book_id = (row.get("bookId") or "").strip()
        self.title = (row.get("title") or "").strip()

        self.author = (row.get("author") or "").strip()
        if not self.author:
            self.author = "Unknown"

        self.genres = self.parse_list(row.get("genres"))
        try:
            if row.get("pages"):
                self.pages = int(row.get("pages"))
                if self.pages <= 0:
                    self.pages = None
            else:
                self.pages = None
        except (ValueError, TypeError):
            self.pages = None

        self.publish_date = row.get("publishDate")

        try:
            if self.publish_date:

                if "/" in self.publish_date:
                    parts = self.publish_date.split("/")
                elif "-" in self.publish_date:
                    parts = self.publish_date.split("-")
                else:
                    parts = self.publish_date.split()

                year = parts[-1]
                self.publication_year = int(year)

                # Convert two-digit years using a predefined century assumption.
                # Years 00-26 represent 2000-2026, while 27-99 represent
                # 1927-1999. This assumption may misinterpret historical dates.
                if len(year) == 2 and year.isdigit():
                    if 0 <= self.publication_year < 27:
                        self.publication_year += 2000
                    elif 27 <= self.publication_year < 100:
                        self.publication_year += 1900

                if self.publication_year < 1 or self.publication_year > 2026:
                    self.publication_year = None

            else:
                self.publication_year = None

        except (ValueError, TypeError, IndexError):
            self.publication_year = None

        try:
            if row.get("rating"):
                self.rating = float(row.get("rating"))
                if not 0 <= self.rating <= 5:
                    self.rating = None
            else:
                self.rating = None

        except (ValueError, TypeError):
            self.rating = None

        try:
            if row.get("price"):
                self.price = float(row.get("price"))
                if not 0 <= self.price < float("inf"):
                    self.price = None
            else:
                self.price = None
        except (ValueError, TypeError):
            self.price = None

        # Parse character names and remove empty and duplicate entries.
        self.characters = self.parse_list(row.get("characters"))
