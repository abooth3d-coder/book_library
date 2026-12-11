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
    owned: bool = False
    owned_input: str = input("Do you own this book? (yes/no): ").strip().lower()
    if owned_input == "yes":
        owned = True

    book: Book = Book(barcode, title, author, genre, year, book_type, owned)
    if not __check_book_exists(barcode): __add_book(book)
    print(f"'{title}' has been added to the library.")


def __add_book(book: Book) -> None:
    """
    Adds a book to the library.
    """
    __books.append(book)


def __check_book_exists(barcode: str) -> bool:
    """
    Checks if a book with the given barcode exists in the library.
    """
    for book in __books:
        if book.get_barcode() == barcode:
            return True
    return False