import json
from dataclasses import asdict

from .models import Book
from .exceptions import (
    DuplicateIDError,
    UnsupportedFormatVersionError,
    CorruptedFileError
)

FORMAT_VERSION = 1


def save_catalog(catalog, filename):
    data = {
        "format_version": FORMAT_VERSION,
        "books": [asdict(book) for book in catalog]
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_catalog(catalog, filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise CorruptedFileError("Неверный формат файла")

        if "format_version" not in data:
            raise CorruptedFileError("Не указана версия формата")

        if data["format_version"] != FORMAT_VERSION:
            raise UnsupportedFormatVersionError("Версия формата не поддерживается")

        if not isinstance(data.get("books"), list):
            raise CorruptedFileError("Неверный список книг")

        new_books = {}

        for item in data["books"]:
            if not isinstance(item, dict):
                raise CorruptedFileError("Неверные данные книги")

            book = Book(**item)

            if book.book_id in new_books:
                raise DuplicateIDError("Повторяющийся ID")

            new_books[book.book_id] = book

    except UnsupportedFormatVersionError:
        raise
    except DuplicateIDError:
        raise CorruptedFileError("В файле есть повторяющиеся ID")
    except CorruptedFileError:
        raise
    except Exception as error:
        raise CorruptedFileError("Не удалось загрузить файл") from error

    catalog._books = new_books