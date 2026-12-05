
# Library Catalog

Python-пакет для работы с каталогом библиотечных книг.

## Возможности

- Создание книг с проверкой корректности данных.
- Добавление и удаление книг из каталога.
- Получение книги по уникальному ID.
- Поиск книг по названию и категории.
- Проверка наличия книги в каталоге.
- Получение количества книг.
- Перебор книг в порядке добавления.
- Индексирование книг по категориям для ускорения поиска.
- Отмена последнего действия с помощью undo.
- Сохранение каталога в JSON-файл и загрузка из него.
- Обработка ошибок при работе с каталогом и файлами.

## Структура проекта

```text
lab_3/
├── library_catalog/
│   ├── __init__.py
│   ├── models.py
│   ├── catalog.py
│   ├── storage.py
│   └── exceptions.py
│
├── tests/
│   ├── test_models.py
│   ├── test_catalog.py
│   └── test_storage.py
│
└── README.md
```

## Описание модулей

- `models.py` — предметная модель книги `Book` и проверка её данных.
- `catalog.py` — класс `BookCatalog` для управления каталогом.
- `storage.py` — сохранение и загрузка каталога в формате JSON.
- `exceptions.py` — пользовательские исключения.
- `__init__.py` — экспорт основных классов и функций пакета.
- `tests/` — автоматические тесты проекта.

## Использование

Пример создания каталога и добавления книги:

```python
from library_catalog import Book, BookCatalog

catalog = BookCatalog()

book = Book(
    "067",
    "Маленькие женщины",
    "Классика",
    1868,
    "Луиза Мэй Олкотт",
    500
)

catalog.add(book)

print(catalog.get("067").name)
```

## Сохранение и загрузка

```python
from library_catalog import save_catalog, load_catalog

save_catalog(catalog, "books.json")

new_catalog = BookCatalog()
load_catalog(new_catalog, "books.json")
```

## Запуск тестов

Для запуска тестов необходимо установить `pytest`:

```bash
pip install pytest
```

Затем из корневой папки проекта выполнить:

```bash
pytest -v
```
