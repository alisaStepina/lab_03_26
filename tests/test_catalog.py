import pytest

from library_catalog.models import Book
from library_catalog.catalog import BookCatalog
from library_catalog.exceptions import DuplicateIDError, BookNotFoundError


def test_add_get_remove():
    catalog = BookCatalog()
    book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)

    catalog.add(book)

    assert len(catalog) == 1
    assert catalog.get("067") == book

    catalog.remove("067")

    assert len(catalog) == 0


def test_duplicate_id():
    catalog = BookCatalog()
    book1 = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)
    book2 = Book("067", "Другая книга", "Классика", 2000, "Другой автор", 300)

    catalog.add(book1)

    with pytest.raises(DuplicateIDError):
        catalog.add(book2)


def test_get_not_found():
    catalog = BookCatalog()

    with pytest.raises(BookNotFoundError):
        catalog.get("999")


def test_remove_not_found():
    catalog = BookCatalog()

    with pytest.raises(BookNotFoundError):
        catalog.remove("999")


def test_find_by_category():
    catalog = BookCatalog()
    book1 = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)
    book2 = Book("052", "Гордость и предубеждение", "Классика", 1796, "Джейн Остин", 400)
    book3 = Book("057", "Джейн Эйр", "Классика", 1846, "Шарлотта Бронте", 450)

    catalog.add(book1)
    catalog.add(book2)
    catalog.add(book3)

    result = catalog.find_by_category("классика")
    assert sorted(result, key=lambda b: b.book_id) == [book2, book3, book1]


def test_find_by_name():
    catalog = BookCatalog()
    book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)

    catalog.add(book)

    assert catalog.find_by_name("МАЛЕНЬКИЕ") == [book]


def test_iteration_order():
    catalog = BookCatalog()
    book1 = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)
    book2 = Book("052", "Гордость и предубеждение", "Классика", 1796, "Джейн Остин", 400)

    catalog.add(book1)
    catalog.add(book2)

    assert list(catalog) == [book1, book2]


def test_contains():
    catalog = BookCatalog()
    book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)

    catalog.add(book)

    assert "067" in catalog
    assert "999" not in catalog


def test_undo_add():
    catalog = BookCatalog()
    book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)

    catalog.add(book)
    assert len(catalog) == 1

    assert catalog.undo() is True
    assert len(catalog) == 0
    assert "067" not in catalog


def test_undo_remove():
    catalog = BookCatalog()
    book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)

    catalog.add(book)
    catalog.remove("067")

    assert len(catalog) == 0
    assert catalog.undo() is True
    assert catalog.get("067") == book


def test_undo_empty():
    catalog = BookCatalog()

    assert catalog.undo() is False