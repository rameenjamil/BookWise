class Book:
    def __init__(self, row):
        self.book_id = row.get("bookId")
        self.title = row.get("title")
        self.author = row.get("author")
        self.genres = row.get("genres")
        self.pages = row.get("pages")
        self.publish_date = row.get("publishDate")
        self.rating = row.get("rating")
        self.price = row.get("price")
        self.characters = row.get("characters")

        # TODO 01: Convert numerical fields
        # and extract publication year.

        # TODO 02: Parse genres and characters.
        # Handle missing and invalid values.
