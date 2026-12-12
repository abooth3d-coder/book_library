"""
Library management module that manages all books in the library system and logic for all the utilities.
"""

from __future__ import annotations

from book_libaray.book import Book

__books: list[Book] = []

def new_book()-> None:
    """
    Creates a new book by prompting the user for input.
    """
    barcode: str = input("Enter the barcode of the book: ")
    title: str = input("Enter the title of the book: ")
    author: str = input("Enter the author of the book: ")
    genre: str = input("Enter the genre of the book: ")
    year: int = int(input("Enter the year of publication of the book: "))
    book_type: str = input("Enter the type of the book (e.g., Hardcover, Paperback, eBook): ")
    read: bool = False
    read_input: str = input("Do you own this book? (yes/no): ").strip().lower()
    if read_input == "yes":
        read = True

    book: Book = Book(barcode, title, author, genre, year, book_type, read)
    if not __check_book_exists(barcode): __add_book(book)
    print(f"'{title}' has been added to the library.")


def __add_book(book: Book) -> None:
    """
    Adds a book to the library.
    """
    __books.append(book)


def __check_book_exists(barcode: str, self=None) -> bool:
    """
    Checks if a book with the given barcode exists in the library.
    """
    for book in self.get_books():
        if book.get_barcode() == barcode:
            return True
    return False


def get_books() -> list[Book]:
    """
    Returns the list of books in the library.
    """
    return __books


def print_books(books_to_print: list[Book]) -> None:
    """
    Prints the list of filtered books to the user.

    :param books_to_print: list of user filtered books of the Book class, a List[Book]
    pre-conditions: books_to_print is not empty
    post-conditions: prints headings template and then prints the list of filtered books
    """
    print("\n- Barcode - Title - Author - genre - year - type - read")
    print("\n_______________________________________________________")
    for book in books_to_print: print(book)


def search_book_by_genre(genre: str) -> list[Book] | None:
    """
    Search Algorithm - User Filter books into a new list by genre keyword.

    pre-conditions: genre is not empty
    post-conditions: initialises filtered_book empty,
                    Safety net check if genre is empty,
                    if empty print error string,
                    otherwise, for each book if keyword is in the book's genre,
                    append to the filtered_books list
    :param genre: a keyword defined by user input, a String
    :return output: a list of books filtered by user keyword parameter, a List[Book]
    """
    filtered_books: list[Book] = []
    if genre == "":
        print("Error: no keyword defined.")
        return None
    for book in __books:
        if genre in book.get_genre():
            filtered_books.append(book)
    return filtered_books