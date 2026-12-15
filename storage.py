from loguru import logger
from models import Book


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        key = (book.title, book.author)

        if key in self.books:
            raise ValueError("Такая книга уже есть в библиотеке")

        self.books[key] = book
        logger.info(f"Добавлена книга: {book.title}")

    def remove_book(self, title, author):
        key = (title, author)

        if key not in self.books:
            raise ValueError("Книга не найдена")

        book = self.books.pop(key)
        logger.info(f"Удалена книга: {title}")
        return book

    def get_book(self, title, author):
        return self.books.get((title, author))

    def calculate_total_copies(self):
        total = sum(book.copies for book in self.books.values())
        logger.info(f"Общее количество экземпляров: {total}")
        return total