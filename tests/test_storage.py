import pytest

from library_catalog.models import Book
from library_catalog.catalog import BookCatalog
from library_catalog.storage import save_catalog, load_catalog
from library_catalog.exceptions import CorruptedFileError, UnsupportedFormatVersionError


def test_save_load(tmp_path):
    catalog = BookCatalog()
    book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)

    catalog.add(book)

    file = tmp_path / "books.json"

    save_catalog(catalog, file)

    new_catalog = BookCatalog()
    load_catalog(new_catalog, file)

    assert len(new_catalog) == 1
    assert new_catalog.get("067") == book


def test_corrupted_json(tmp_path):
    file = tmp_path / "books.json"
    file.write_text("{bad json", encoding="utf-8")

    catalog = BookCatalog()

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, file)


def test_unsupported_version(tmp_path):
    file = tmp_path / "books.json"
    file.write_text('{"format_version": 99, "books": []}', encoding="utf-8")

    catalog = BookCatalog()

    with pytest.raises(UnsupportedFormatVersionError):
        load_catalog(catalog, file)


def test_no_partial_changes(tmp_path):
    catalog = BookCatalog()
    old_book = Book("067", "Маленькие женщины", "Классика", 1868, "Луиза Мэй Олкотт", 500)
    catalog.add(old_book)

    file = tmp_path / "books.json"

    file.write_text(
        '{"format_version": 1, "books": ['
        '{"book_id": "052", "name": "Гордость и предубеждение", "category": "Классика", '
        '"year": 1796, "author": "Джейн Остин", "pages": 400},'
        '{"book_id": "057", "name": "Джейн Эйр", "category": "Классика", '
        '"year": 1846, "author": "Шарлотта Бронте", "pages": 0}'
        ']}',
        encoding="utf-8"
    )

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, file)

    assert len(catalog) == 1
    assert catalog.get("067") == old_book
    assert "052" not in catalog