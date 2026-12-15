import pytest
from pydantic import ValidationError

from models import Book
from storage import Library


@pytest.fixture
def library():
    return Library()


@pytest.fixture
def book():
    return Book(
        title="Мастер и Маргарита",
        author="Михаил Булгаков",
        year=1967,
        copies=4
    )


def test_create_book(book):
    assert book.title == "Мастер и Маргарита"
    assert book.author == "Михаил Булгаков"
    assert book.year == 1967
    assert book.copies == 4


def test_empty_title():
    with pytest.raises(ValidationError):
        Book(title="", author="Автор", year=2000, copies=1)


def test_empty_author():
    with pytest.raises(ValidationError):
        Book(title="Книга", author="   ", year=2000, copies=1)


def test_invalid_year():
    with pytest.raises(ValidationError):
        Book(title="Книга", author="Автор", year=1200, copies=1)


def test_zero_copies():
    with pytest.raises(ValidationError):
        Book(title="Книга", author="Автор", year=2000, copies=0)


def test_add_book(library, book):
    library.add_book(book)

    assert library.get_book(book.title, book.author) == book


def test_add_duplicate_book(library, book):
    library.add_book(book)

    with pytest.raises(ValueError):
        library.add_book(book)


def test_remove_book(library, book):
    library.add_book(book)

    removed = library.remove_book(book.title, book.author)

    assert removed == book
    assert library.get_book(book.title, book.author) is None


def test_remove_unknown_book(library):
    with pytest.raises(ValueError):
        library.remove_book("Неизвестная книга", "Неизвестный автор")


def test_calculate_total_copies(library):
    library.add_book(
        Book(title="Книга 1", author="Автор 1", year=2000, copies=4)
    )
    library.add_book(
        Book(title="Книга 2", author="Автор 2", year=2010, copies=6)
    )

    assert library.calculate_total_copies() == 10


def test_empty_library_total(library):
    assert library.calculate_total_copies() == 0