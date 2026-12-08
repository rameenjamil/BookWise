class Book:
    """
    Represents an individual book within the Book Wise application.

    Stores book information extracted from a CSV record, including
    book ID, title, author, genres, page count, publication date,
    publication year, rating, price and characters.

    Provides methods to clean text values, convert numerical values,
    extract publication years and remove duplicate entries from
    genre and character lists.

    Checks whether the mandatory book ID and title are available.
    Missing or invalid numerical values are stored as None, missing
    authors are stored as "Unknown", and missing genre or character
    information is stored as an empty list.

    Prepares book records for searching, filtering and
    similarity-based recommendations.
    """

    def parse_list(self, value):
        """
        Converts a string containing comma-separated values into a
        cleaned Python list.

        Removes surrounding square brackets, separates the values
        using commas and removes surrounding spaces and single
        quotation marks from each item.

        Only adds non-empty items that are not already present in
        the list, preventing duplicate entries while preserving
        their original order.

        Used to prepare genre and character information extracted
        from the CSV dataset.

        Args:
            value: A string containing comma-separated values.

        Returns:
            A list of unique, non-empty strings.
            An empty list if the original value is missing or empty.
        """
        clean_list = []

        if value:
            value = value.strip("[]")
            value = value.split(",")

            for item in value:
                item = item.strip()
                item = item.strip("'")
                # Only adds non-empty items that are not already in the list.
                if item and item not in clean_list:
                    clean_list.append(item)

        return clean_list

    def is_valid(self):
        """
        Checks whether the book contains the mandatory information
        required to be included in the application.

        Verifies that both the book ID and title are available.
        Other attributes, such as author, page count, rating and
        price, are not required for a book to be considered valid.

        Used during data loading to prevent records with missing
        mandatory information from entering the book collection.

        Returns:
            True if both the book ID and title are available.
            False if either mandatory field is missing or empty.
        """
        if not self.book_id or not self.title:
            return False
        else:
            return True

    def parse_number(self, value, number_type, minimum, maximum):
        """
        Converts a value into a numerical data type and checks
        whether it falls within the permitted range.

        Supports integer and floating-point conversion for book
        attributes such as page count, rating and price.

        Checks that the original value is not missing or empty
        before attempting the conversion. Rejects numbers outside
        the permitted range, infinity and invalid numerical values.

        Handles ValueError and TypeError exceptions to prevent
        invalid data from interrupting the data loading process.

        Args:
            value: The original value extracted from the CSV record.
            number_type: The conversion type, either int or float.
            minimum: The minimum permitted numerical value.
            maximum: The maximum permitted numerical value.

        Returns:
            The converted numerical value if it is valid and contained
            within the permitted range.
            None if the value is missing, empty or invalid.
        """
        try:
            if value is not None and value != "":
                number = number_type(value)

                # avoids invalid numbers and infinity
                if minimum <= number <= maximum and number < float("inf"):
                    return number

            return None

        except (ValueError, TypeError):
            return None

    def parse_year(self, publish_date):
        """
        Extracts and validates the publication year from a date string.

        Separates the publication date into individual parts using
        forward slashes, hyphens or spaces, depending on its format.

        Assumes that the last part of the date represents the
        publication year and converts it into an integer.

        Converts two-digit years into four-digit years using a
        predefined century assumption. Years from 00 to 26 are
        treated as 2000 to 2026, while years from 27 to 99 are
        treated as 1927 to 1999.

        This assumption may incorrectly interpret some historical
        publication dates.

        Checks that the resulting year is between 1 and 2026.
        Handles ValueError, TypeError and IndexError exceptions
        to prevent invalid dates from interrupting data loading.

        Args:
            publish_date: The original publication date extracted
                from the CSV record.

        Returns:
            The publication year as an integer if valid.
            None if the publication date is missing or the year
            cannot be extracted or validated.
        """
        try:
            if publish_date:

                # Splits the date depending on its format.
                if "/" in publish_date:
                    parts = publish_date.split("/")
                elif "-" in publish_date:
                    parts = publish_date.split("-")
                else:
                    parts = publish_date.split()

                # Extracts and converts the last part of the date.
                year = parts[-1]
                publication_year = int(year)

                # Converts two-digit years into four-digit years.
                if len(year) == 2 and year.isdigit():
                    if 0 <= publication_year < 27:
                        publication_year += 2000
                    elif 27 <= publication_year < 100:
                        publication_year += 1900

                # Validates the publication year.
                if 1 <= publication_year <= 2026:
                    return publication_year

            return None

        except (ValueError, TypeError, IndexError):
            return None

    def __init__(self, row):
        """
        Initialises a Book object using information from a CSV record.

        Extracts the book ID, title and author, removing unnecessary
        surrounding spaces from these values. Missing book IDs and
        titles are stored as empty strings, while missing author
        names are replaced with "Unknown".

        Uses the parse_list method to convert genre and character
        information into lists and remove duplicate entries.

        Uses the parse_number method to convert and validate
        numerical attributes according to the following rules:
        Page count: A positive integer.
        Rating: A floating-point number between 0 and 5.
        Price: A finite, non-negative floating-point number.

        Stores the original publication date and uses the parse_year
        method to extract and validate the publication year.
        Missing or invalid numerical values are stored as None.
        Missing genre and character information is stored as
        an empty list.

        Args:
            row: A dictionary containing the column names and
                corresponding values of an individual CSV record.
        """

        # Cleans mandatory identification fields.
        self.book_id = (row.get("bookId") or "").strip()
        self.title = (row.get("title") or "").strip()

        # Handles missing author names.
        self.author = (row.get("author") or "").strip()
        if not self.author:
            self.author = "Unknown"

        # Parses genres and removes duplicate entries.
        self.genres = self.parse_list(row.get("genres"))

        # Converts and validates numerical attributes.
        self.pages = self.parse_number(
            row.get("pages"), int, 1, float("inf")
        )

        # Extracts and validates the publication year.
        self.publish_date = row.get("publishDate")
        self.publication_year = self.parse_year(self.publish_date)

        self.rating = self.parse_number(
            row.get("rating"), float, 0, 5
        )

        self.price = self.parse_number(
            row.get("price"), float, 0, float("inf")
        )

        # Parses character names and removes duplicate entries.
        self.characters = self.parse_list(row.get("characters"))
