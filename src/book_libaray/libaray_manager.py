"""
Library management module that manages all books in the library system and logic for all the utilities.
"""

from __future__ import annotations  # imports annotations compatability #

from book_libaray.book import Book  #import Book class #

__books: dict[str, Book] = {}


def new_book() -> None:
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
    __get_books()[barcode] = book


def __check_book_exists(barcode: str) -> bool:
    """
    Checks if a book with the given barcode exists in the library.
    """
    return barcode in __get_books()


def __get_books() -> dict[str, Book]:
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
    all_books: list[Book] = list(__get_books().values())
    if not all_books:
        print("no book in library, please add books")
    else:
        __print_books(all_books)


def __print_books(books_to_print: list[Book] | None) -> None:
    """
    Prints the list of filtered books to the user.

    :param books_to_print: list of user filtered books of the Book class, a List[Book]
    pre-conditions: books_to_print is not empty
    post-conditions: prints headings template and then prints the list of filtered books
    """
    if books_to_print is None:
        print("No books found")
        return
    else:
        index = 0
        print("\n- Barcode - Title - Author - genre - year - type - read")
        print("\n_______________________________________________________")
        for book in books_to_print:
            print(f"{index} - {book}")
            index += 1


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
                    append to the searched_books list,
                    filtered_book list sort by primarily by genre then secondly by title
    :param genre: a keyword defined by user input, a String
    :return output: a list of books filtered by user keyword parameter, a List[Book]
    """
    if not keyword_checker(genre):
        return None
    searched_books: list[Book] = []
    for book in __get_books().values():
        if genre in book.get_genre():
            searched_books.append(book)
    searched_books.sort(key=lambda b: (b.get_genre(), b.get_title()))
    return searched_books


def search_book_by_title(title: str) -> list[Book] | None:
    """
    Search Algorithm - User search books into a new list by title keyword.

    pre-conditions: title is not empty
    post-conditions: initialises filtered_book empty,
                    Safety net check if title is empty,
                    otherwise, for each book if keyword is in the book's title,
                    append to the searched_books list,
                    filtered_book list sort by primarily by title then secondly by author
    :param title: a keyword defined by user input, a String
    :return output: a list of books filtered by user keyword parameter, a List[Book]
    """
    if not keyword_checker(title):
        return None
    searched_books: list[Book] = []
    for book in __get_books().values():
        if title in book.get_title():
            searched_books.append(book)
    searched_books.sort(key=lambda b: (b.get_title(), b.get_author()))
    return searched_books


def remove_book() -> None:
    """
    User removes a book from the library.
    
    input: None
    Output: None
    pre-conditions: book dictionary ≠ empty
    post-conditions: Exercute prompt_search_selecting_operations() to generate a chosen book,
                    if selected_book is None,
                        return
                    otherwise, gets the barcode of the chosen book,
                    removes the chosen book from the dictionary,
                    prints a success message to user.
    """
    selected_book: Book | None = __prompt_search_selecting_operations()
    if selected_book is None: return
    selected_barcode = selected_book.get_barcode()
    del __get_books()[selected_barcode]
    print("Book successfully removed.")


def read_book() -> None:
    """
    User toggle read to a book in library.

    input: None
    output: None
    pre-conditions: book dictionary ≠ empty
    post-conditions: Exercute prompt_search_selecting_operations() to generate a chosen book,
                    if selected_book is None,
                        return
                    otherwise, gets the barcode of chosen book,
                    using the barcode to find selected book in Book dictionary and assigning to found_books,
                    if book read in found_book is false:
                        toggle the read field of the chosen book.
                        prints read confirm message.
                    otherwise, print book already read.
    """
    selected_book: Book | None = __prompt_search_selecting_operations()
    if selected_book is None:
        return
    selected_barcode = selected_book.get_barcode()
    found_book: Book = __get_books()[selected_barcode]
    if not found_book.get_read():
        found_book.set_read(True)
        print("Book have now been read")
    else:
        print("Book already read")


def __filter_results(searched_books: list[Book]) -> list[Book]:
    """
    filter search results by user.

    input: a list; list of books that represents searched books
    output: a list, list of books that represents of filtered books
    pre-conditions: searched_books ≠ empty
    post-conditions: Initialise filtered_list with searched_books
                    guides user into a series of different filters,
                    if user selects that filter:
                        while is not valid:
                            prompts user to enter a keyword to filter.
                            for each book, if keyword is in list:
                                then remove book,
                            ask user if they want to filter again,
                                then repeat
                                otherwise, set valid to True.
                    return filtered_list.
    """
    filtered_list: list[Book] = searched_books.copy()
    filter_types: list[str] = ["title", "author", "genre","read"]
    keyword: str = ""
    for filter_type in filter_types:
        is_valid: bool = False
        while not is_valid:
            __print_filter_type_prompt(filter_type)
            if filter_type != "read" or keyword != "":
                __filtering(keyword, filtered_list, filter_type)
            else:
                if input("Would you like to filter by read? yes or no").strip().lower() == "yes":
                    read: bool = input("Would you like to filter books by if read? yes or no?").strip().lower() == "yes"
                    filtered_list = __filtering_read(read, filtered_list)
            is_valid = __filter_again_prompt()
    return filtered_list


def __print_filter_type_prompt(filter_type: str) -> str | bool:
    """
    Helper Method to print prompt and capture filter keyword.

    input: filter_type, a String - represents the filter option.
    output: keyword, a String - that represents the Keyword user is filtering.
                    OR a Boolean -  that presents the users read filter option,
    pre-conditions: True
    post-conditions: initilise keyword,
                    checks and match the keyword to the filter option,
                    if filter type is title, author or genre,
                        then, prints filter option choice prompt confirmation,
                            if yes, then prompts user to enter a keyword to filter and assign to keyword.
                    otherwise if read, prints read filter option choice prompt confirmation
                            if yes, then prompts user if read or not read option then assign to keyword.
                    returns filter_list
    """
    keyword: str | bool = ""
    if filter_type in ("title", "genre", "author"):
        confirm = (
            input(f"Would you like to filter by {filter_type}? yes or no: ")
            .strip()
            .lower()
        )
        if confirm == "yes":
            keyword = input(f"Please enter {filter_type} you want to filter: ").strip().lower()

    elif filter_type == "read":
        confirm = (
            input("Would you like to filter by read status? yes or no: ")
            .strip()
            .lower()
        )
        if confirm == "yes":
            keyword = (
                input("Filter for books you have read? yes or no: ").strip().lower()
                == "yes"
            )
    return keyword


def __filtering_read(read: bool, book_list: list[Book]) -> list[Book]:
    """
    Helper method that filters books that have been read
    
    input: a boolean, read represents of users read book filter,
           a List, book_list represents a list of searched books,
    output: a list, represents a list of filtered books,
    pre-conditions: keyword ≠ empty,
                    book_list ≠ empty, book_list[Book 0...n]
    post-condition: create a new_list,
                        for each book in book_list:
                            if user filter is read and book is not read or 
                            user filter is not read and book is read:
                                append to new_list
                    return the new_list filtered.
    """
    new_list: list[Book] = []
    for book in book_list:
        if (
            read
            and not book.get_read()
            or not read
            and book.get_read()):
            new_list.append(book)
    return new_list


def __filtering(keyword: str, book_list: list[Book], filter_option: str) -> list[Book]:
    """
    Helper method determine what is the filter and filter out any book with the users' keyword.

    input: a String, keyword represents the users keyword,
           a List, book_list represents a list of searched books,
           a String, filter_options represents the type of filtering is occurring.
    output: a list, represents a list of filtered books,
    pre-conditions: keyword ≠ empty,
                    book_list ≠ empty, book_list[Book 0...n]
                    filter_option ≠ empty.
    post-conditions: create a new_list,
                     for each book in book_list:
                        if filter_option is title or author and keyword is not in their respected filter:
                            then, append to the new_list,
                        otherwise, do nothing (skipping that book),
                    return the new_list filtered.
    """
    new_list: list[Book] = []
    for book in book_list:
        if (
            filter_option == "title"
            and keyword not in book.get_title()
            or filter_option == "genre"
            and keyword not in book.get_genre()
            or filter_option == "author"
            and keyword not in book.get_author()
        ): 
            new_list.append(book)
    return new_list


def __filter_again_prompt() -> bool:
    """
    Helper method to prompt user to filter again and assign return yes or no.

    post-condition: prints to user, if user enter no then return True to assign to is_valid to break while loop,
                    otherwise, return False to continue the while loop.
    """
    return input("Would you like to filter by author again? yes or no?").strip().lower() == "no"


def __prompt_search_selecting_operations() -> Book | None:
    """
    channels user into the prompt, search and selecting book operations.

    input: None
    output: a Book or a None, represents a value of a selected Book or no book,
    pre-conditions: True
    post-conditions: prompts user to search by title,
                    searches book dictionary with the user keyword,
                    list of books is passed user_selecting_book method,
    """
    book_title: str = input("Please title of book you want to find:").strip().lower()
    option_list: list[Book] | None = search_book_by_title(book_title)
    return __user_selecting_book(option_list)


def __user_selecting_book(option_list: list[Book] | None) -> Book | None:
    """
    Prints list to user and then user selects a book the need.

    Input: a list of Books or None, value that represents a list of filtered books or No Books
    Output: a Book, value that represents a Book the user chose.
    pre-condition: True
    post-conditions: if option list is None,
                        prints a no books found message to user and returns,
                    prints all found books,
                    gets the length of the list using helper __get_length(),
                    if length of option list is 1,
                        prompts user to confirm selection (returns if declined),
                    otherwise, prompts user to select the index of the book
                        (prints an error and aborts if index is out of range),
    """
    if option_list is None:
        print("No books found.")
        return None
    else:
        list_length: int = __get_length(option_list)
        __print_books(option_list)
        selected_index: int
        if list_length == 0:
            print("No books found.")
            return None
        elif list_length == 1:
            response: str = (
                input("single book, do you want to select this book? yes/no").strip().lower()
            )
            if response == "no" or response == "n":
                return None
            else: selected_index = 0
        else:
            selected_index = int(input("Please select the book:"))
            if selected_index > list_length - 1 or selected_index < 0:
                __print_errors(selected_index, list_length)
                return None
        return option_list[selected_index]


def __print_errors(selected_index: int, list_length: int) -> None:
    """
    prints error messages to user.
    """
    if selected_index > list_length - 1:
        print("Selection cannot be higher than search result length")
    elif selected_index < 0:
        print("Selection cannot be lower than 0")
    print("Aborting!")


def __get_length(object_list: list[Book] | None) -> int:
    """
    get the length of the list parameter.

    :param object_list: a list of book or None object to represents a list books or no books
    :return: an integer, represents how many books in list
    pre-condition: True
    post-condition: return an integer of number of books in list,
                    if list is None returns 0,
                    otherwise, return the length of the list.
    """
    return len(object_list) if object_list is not None else 0
