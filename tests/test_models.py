import pytest

from library_catalog.models import Book
from library_catalog.exceptions import InvalidBookError


def test_create_book():
    book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)

    assert book.name == "Маленькие женщины"
    assert book.author == "Луиза Мэй Олкотт"
    assert book.year == 1868


def test_invalid_book():
    with pytest.raises(InvalidBookError):
        Book("", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)


def test_invalid_pages():
    with pytest.raises(InvalidBookError):
        Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 0)


