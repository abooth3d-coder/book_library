"""
This module contains the UserHub class, which serves as the central hub for user interactions in the library management system.
The UserHub class provides methods for creating new books and managing the library.
It imports the library_manager module to utilize the new_book function for creating new books.
The main function serves as the entry point for the UserHub application, initializing the UserHub class
"""

import libaray_manager


def main():
    """
    The main function serves as the entry point for the UserHub application.
    It initializes the UserHub class, which manages user interactions and book management.
    """
    UserHub()

class UserHub:
    """
    The UserHub class serves as the central hub for user interactions in the library management system.
    It provides methods for creating new books and managing the library.
    """
    def __init__(self) ->None:
        libaray_manager.new_book()


if __name__ == "__main__":
    main()