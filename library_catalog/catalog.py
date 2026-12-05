
from .models import Book
from .exceptions import InvalidBookError, DuplicateIDError, BookNotFoundError

class BookCatalog:
    def __init__(self):
        self._books = {}
        self._category_index = {}
        self._history = []

    def _add_to_index(self, book):
        category = book.category.casefold()
        if category not in self._category_index:
            self._category_index[category] = {}
        self._category_index[category][book.book_id] = book

    def _remove_from_index(self, book):
        category = book.category.casefold()
        del self._category_index[category][book.book_id]
        if not self._category_index[category]:
            del self._category_index[category]

    def _rebuild_index(self):
        self._category_index = {}
        for book in self._books.values():
            self._add_to_index(book)

    def add(self, item):
        if not isinstance(item, Book):
            raise InvalidBookError("Это не книга")
        if item.book_id in self._books:
            raise DuplicateIDError("Такой ID уже существует")

        self._books[item.book_id] = item
        self._add_to_index(item)
        self._history.append(("add", item))

    def get(self, item_id):
        if item_id not in self._books:
            raise BookNotFoundError("Книга не найдена")
        return self._books[item_id]

    def remove(self, item_id):
        if item_id not in self._books:
            raise BookNotFoundError("Книга не найдена")

        book = self._books[item_id]
        del self._books[item_id]
        self._remove_from_index(book)
        self._history.append(("remove", book))

    def find_by_category(self, category):
        category = category.casefold()
        if category not in self._category_index:
            return []
        return list(self._category_index[category].values())

    def find_by_name(self, query):
        return [book for book in self._books.values()
                if query.casefold() in book.name.casefold()]

    def undo(self):
        if not self._history:
            return False

        action, book = self._history.pop()

        if action == "add":
            del self._books[book.book_id]
            self._remove_from_index(book)
        else:
            self._books[book.book_id] = book
            self._add_to_index(book)

        return True

    def __len__(self):
        return len(self._books)

    def __iter__(self):
        return iter(self._books.values())

    def __contains__(self, item_id):
        return item_id in self._books