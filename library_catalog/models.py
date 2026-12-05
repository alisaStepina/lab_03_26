from dataclasses import dataclass
from .exceptions import InvalidBookError


@dataclass
class Book:
    book_id: str
    name: str
    category: str
    year: int
    author: str
    pages: int

    def __post_init__(self):
        if not isinstance(self.book_id, str) or not self.book_id.strip():
            raise InvalidBookError("Некорректный ID")
        if not isinstance(self.name, str) or not self.name.strip():
            raise InvalidBookError("Некорректное название")
        if not isinstance(self.category, str) or not self.category.strip():
            raise InvalidBookError("Некорректная категория")
        if type(self.year) is not int or self.year <= 0:
            raise InvalidBookError("Некорректный год")
        if not isinstance(self.author, str) or not self.author.strip():
            raise InvalidBookError("Некорректный автор")
        if type(self.pages) is not int or self.pages <= 0:
            raise InvalidBookError("Некорректное количество страниц")