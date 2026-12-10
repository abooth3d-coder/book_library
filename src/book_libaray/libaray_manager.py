from book_libaray.book import Book


def new_book()-> Book:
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


    return Book(barcode, title, author, genre, year, book_type, owned)