
class Book:

    def __init__(self, barcode: str, title : str , author : str, genre : str, year : int, book_type : str, owned: bool) -> None:
        self.barcode = barcode
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.book_type = book_type
        self.owned = owned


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

    def get_owned(self) -> bool:
        """
        Returns whether the book is owned or not.
        """
        return self.owned


    def edit_title(self, new_title: str) -> None:
        """
        Edits the title of the book.
        """
        self.title = new_title


    def edit_author(self, new_author: str) -> None:
        """
        Edits the author of the book.
        """
        self.author = new_author


    def edit_genre(self, new_genre: str) -> None:
        """
        Edits the genre of the book.
        """
        self.genre = new_genre


    def edit_year(self, new_year: int) -> None:
        """
        Edits the year of publication of the book.
        """
        self.year = new_year


    def edit_book_type(self, new_book_type: str) -> None:
        """
        Edits the type of the book.
        """
        self.book_type = new_book_type


    def set_owned(self, value: bool) -> None:
        """
        Sets the ownership status of the book.
        """
        self.owned = value