"""
Library management module that manages all books in the library system and logic for all the utilities.
"""

from __future__ import annotations  # imports annotations compatability #

from book_libaray.book import Book  #import Book class #

__books: dict[str,Book] = {}

def new_book()-> None:
    """
    Creates a new book by prompting the user for input.
    """
    barcode: str = input("Enter the barcode of the book: ").strip()
    if __check_book_exists(barcode):
        print(f"A book with barcode '{barcode}' already exists in the library.")
        return
    title: str = input("Enter the title of the book: ").strip()
    author: str = input("Enter the author of the book: ").strip()
    genre: str = input("Enter the genre of the book: ").strip()
    try:
        year: int = int(input("Enter the year of publication of the book: "))
    except ValueError:
        print("Invalid year. Book was not added.")
        return
    book_type: str = input("Enter the type of the book (e.g., Hardcover, Paperback, eBook): ").strip()
    read_input: str = input("Have you read this book? (yes/no): ").strip().lower()
    read: bool = read_input == "yes"
    book: Book = Book(
        barcode,
        title.lower(),
        author.lower(),
        genre.lower(),
        year,
        book_type.lower(),
        read
    )
    __add_book(barcode, book)
    print(f"'{title}' has been added to the library.")


def __add_book(barcode: str, book: Book) -> None:
    """
    Adds a book to the library.
    """
    get_books()[barcode] = book


def __check_book_exists(barcode: str) -> bool:
    """
    Checks if a book with the given barcode exists in the library.
    """
    return barcode in get_books()


def get_books() -> dict[str,Book]:
    """
    Returns the list of books in the library.
    """
    return __books


def print_all_books() -> None:
    """
    Passes all books stored in the __books list to the print_books method.

    Inputs: None
    Outputs: None
    pre-condition: True
    post-conditions: Adds all books in a local hold field,
                    Safety net check __books,
                    if __books is empty then print error message,
                    otherwise, pass __books to the print_books method
    """
    all_books: list[Book] = list(get_books().values())
    if not all_books:
        print("no book in library, please add books")
    else:
        print_books(all_books)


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


def keyword_checker(keyword: str) -> bool:
    """
    Decision Problem - checks if the user-defined keyword is valid.

    :param keyword: a String, a user-defined keyword
    :return: a Boolean that represent a yes or no value validation
    pre-conditions: True
    post conditions: Safety net check if keyword is valid,
                    if not print error string then return False
                    otherwise return True,
    """
    if not keyword or not keyword.strip():
        print("Error: no keyword defined.")
        return False
    return True


def search_book_by_genre(genre: str) -> list[Book] | None:
    """
    Search Algorithm - User Filter books into a new list by genre keyword.

    pre-conditions: genre is not empty
    post-conditions: initialises filtered_book empty,
                    Safety net check if genre is empty,
                    otherwise, for each book if keyword is in the book's genre,
                    append to the filtered_books list,
                    filtered_book list sort by primarily by genre then secondly by title
    :param genre: a keyword defined by user input, a String
    :return output: a list of books filtered by user keyword parameter, a List[Book]
    """
    if not keyword_checker(genre):
        return None
    filtered_books: list[Book] = []
    for book in get_books().values():
        if genre in book.get_genre():
            filtered_books.append(book)
    filtered_books.sort(key=lambda b: (b.get_genre(), b.get_title()))
    return filtered_books


def search_book_by_title(title: str) -> list[Book] | None:
    """
    Search Algorithm - User Filter books into a new list by title keyword.

    pre-conditions: title is not empty
    post-conditions: initialises filtered_book empty,
                    Safety net check if title is empty,
                    otherwise, for each book if keyword is in the book's title,
                    append to the filtered_books list,
                    filtered_book list sort by primarily by title then secondly by author
    :param title: a keyword defined by user input, a String
    :return output: a list of books filtered by user keyword parameter, a List[Book]
    """
    if not keyword_checker(title):
        return None
    filtered_books: list[Book] = []
    for book in get_books().values():
        if title in book.get_title():
            filtered_books.append(book)
    filtered_books.sort(key=lambda b: (b.get_title(), b.get_author()))
    return filtered_books