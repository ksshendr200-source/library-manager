from pathlib import Path

from loguru import logger
from models import Book
from storage import Library


def main():
    Path("logs").mkdir(exist_ok=True)

    logger.add(
        "logs/library.log",
        rotation="1 MB",
        encoding="utf-8"
    )

    logger.info("Запуск системы учёта библиотеки")

    library = Library()

    try:
        books = [
            Book(
                title="Мастер и Маргарита",
                author="Михаил Булгаков",
                year=1967,
                copies=4
            ),
            Book(
                title="Преступление и наказание",
                author="Фёдор Достоевский",
                year=1866,
                copies=3
            ),
            Book(
                title="451 градус по Фаренгейту",
                author="Рэй Брэдбери",
                year=1953,
                copies=5
            )
        ]

        for book in books:
            library.add_book(book)

        print("Каталог библиотеки:\n")

        for book in library.books.values():
            print(
                f"Название: {book.title}\n"
                f"Автор: {book.author}\n"
                f"Год издания: {book.year}\n"
                f"Количество экземпляров: {book.copies}\n"
            )

        total = library.calculate_total_copies()

        print(f"Всего экземпляров в библиотеке: {total}")

        logger.info("Работа программы завершена")

    except Exception as error:
        logger.error(f"Ошибка выполнения программы: {error}")
        print(f"Произошла ошибка: {error}")


if __name__ == "__main__":
    main()