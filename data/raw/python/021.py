"""Search and paginate a local book catalog."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    title: str
    author: str
    year: int
    tags: tuple[str, ...]


def search_books(
    books: list[Book], query: str = "", tag: str | None = None
) -> list[Book]:
    term = query.strip().casefold()
    wanted_tag = tag.strip().casefold() if tag else None
    matches = [
        book for book in books
        if term in book.title.casefold() or term in book.author.casefold()
        if wanted_tag is None or wanted_tag in {value.casefold() for value in book.tags}
    ]
    return sorted(matches, key=lambda book: (book.title.casefold(), book.year))


def page(items: list[Book], number: int, size: int) -> tuple[list[Book], int]:
    if number < 1 or size < 1:
        raise ValueError("page number and page size must be positive")
    total_pages = (len(items) + size - 1) // size
    start = (number - 1) * size
    return items[start:start + size], total_pages


def main() -> None:
    catalog = [
        Book("Small Systems", "Mira Vale", 2024, ("design", "software")),
        Book("A Garden Notebook", "Ari Cole", 2022, ("gardening",)),
        Book("Useful Python", "Jo Reed", 2025, ("software", "learning")),
    ]
    found = search_books(catalog, query="python", tag="learning")
    current, page_count = page(found, 1, 10)
    print(f"Page 1 of {page_count}:")
    for book in current:
        print(f"{book.title} — {book.author} ({book.year})")


if __name__ == "__main__":
    main()
