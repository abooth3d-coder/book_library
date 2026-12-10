
class Book:

    def __init__(self, barcode: str, title : str , author : str, genre : str, year : int, book_type : str) -> None:
        self.barcode = barcode
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.book_type = book_type

    def get_title(self) -> str:
        """
        Returns the title of the book.
        """
        return self.title

    def get_author(self) -> str:
        """
        Returns the author of the book.
        """
        return self.author

    def get_genre(self) -> str:
        """
        Returns the genre of the book.
        """
        return self.genre

    def get_year(self) -> int:
        """
        Returns the year of publication of the book.
        """
        return self.year

    def get_book_type(self) -> str:
        """
        Returns the type of the book.
        """
        return self.book_type
