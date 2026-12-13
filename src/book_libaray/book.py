"""
This module contains the Book class, which represents a book in the library.
The Book class has attributes for the barcode, title, author, genre, year of publication,
the type of the book (e.g., Hardcover, Paperback, eBook), and whether the book is owned or not.
"""
class Book:
    """
    Represents a book in the library.

    pre_conditions: True
    Inputs:
        barcode, a String: The barcode of the book.
        title, a String: The title of the book.
        author, a String: The author of the book.
        genre, a String: The genre of the book.
        year, an Integer: The year of publication of the book.
        book_type, a String: The type of the book.
        read, a Boolean: Whether the book is read or not.
    Outputs: None
    Post-Condition: all book values initialised.
    """
    def __init__(self, barcode: str, title : str, author : str, genre : str, year : int, book_type : str, read: bool) -> None:
        self.__barcode = barcode
        self.__title = title
        self.__author = author
        self.__genre = genre
        self.__year = year
        self.__book_type = book_type
        self.__read = read

    def get_barcode(self) -> str:
        """
        Returns the barcode of the book.
        """
        return self.__barcode

    def get_title(self) -> str:
        """
        Returns the title of the book.
        """
        return self.__title


    def get_author(self) -> str:
        """
        Returns the author of the book.
        """
        return self.__author


    def get_genre(self) -> str:
        """
        Returns the genre of the book.
        """
        return self.__genre


    def get_year(self) -> int:
        """
        Returns the year of publication of the book.
        """
        return self.__year


    def get_book_type(self) -> str:
        """
        Returns the type of the book.
        """
        return self.__book_type

    def get_read(self) -> bool:
        """
        Returns whether the book is owned or not.
        """
        return self.__read


    def edit_title(self, new_title: str) -> None:
        """
        Edits the title of the book.
        """
        self.__title = new_title


    def edit_author(self, new_author: str) -> None:
        """
        Edits the author of the book.
        """
        self.__author = new_author


    def edit_genre(self, new_genre: str) -> None:
        """
        Edits the genre of the book.
        """
        self.__genre = new_genre


    def edit_year(self, new_year: int) -> None:
        """
        Edits the year of publication of the book.
        """
        self.__year = new_year


    def edit_book_type(self, new_book_type: str) -> None:
        """
        Edits the type of the book.
        """
        self.__book_type = new_book_type


    def set_read(self, value: bool) -> None:
        """
        Sets the ownership status of the book.
        """
        self.__read = value

    def __str__(self) -> str:
        """
        Returns a string that represents the record of the book.
        """
        return (self.__barcode +
                " - " + self.__title +
                " - " + self.__author +
                " - " + self.__genre +
                " - " + str(self.__year) +
                " - " + self.__book_type +
                " - " + str(self.__read))