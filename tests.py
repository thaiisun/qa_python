import pytest
from main import BooksCollector


class TestBooksCollector:


    def test_add_new_book(self):
        collector = BooksCollector()

        collector.add_new_book("Гарри Поттер")

        assert "Гарри Поттер" in collector.books_genre



    @pytest.mark.parametrize(
        "book_name",
        [
            "Война и мир",
            "1984",
            "Алиса в стране чудес"
        ]
    )
    def test_add_new_book_without_genre(self, book_name):
        collector = BooksCollector()

        collector.add_new_book(book_name)

        assert collector.get_book_genre(book_name) == ""



    def test_set_book_genre(self):
        collector = BooksCollector()

        collector.add_new_book("Дюна")
        collector.set_book_genre("Дюна", "Фантастика")

        assert collector.get_book_genre("Дюна") == "Фантастика"



    def test_get_book_genre(self):
        collector = BooksCollector()

        collector.add_new_book("Дюна")
        collector.set_book_genre("Дюна", "Фантастика")

        assert collector.get_book_genre("Дюна") == "Фантастика"



    @pytest.mark.parametrize(
        "genre, expected",
        [
            ("Фантастика", ["Дюна"]),
            ("Комедии", ["Шрек"])
        ]
    )
    def test_get_books_with_specific_genre(self, genre, expected):
        collector = BooksCollector()

        collector.add_new_book("Дюна")
        collector.add_new_book("Шрек")

        collector.set_book_genre("Дюна", "Фантастика")
        collector.set_book_genre("Шрек", "Комедии")

        assert collector.get_books_with_specific_genre(genre) == expected



    def test_get_books_genre(self):
        collector = BooksCollector()

        collector.add_new_book("Дюна")

        assert collector.get_books_genre() == {
            "Дюна": ""
        }



    def test_get_books_for_children(self):
        collector = BooksCollector()

        collector.add_new_book("Шрек")
        collector.add_new_book("Оно")

        collector.set_book_genre("Шрек", "Мультфильмы")
        collector.set_book_genre("Оно", "Ужасы")

        assert collector.get_books_for_children() == [
            "Шрек"
        ]



    def test_add_book_in_favorites(self):
        collector = BooksCollector()

        collector.add_new_book("Дюна")
        collector.add_book_in_favorites("Дюна")

        assert collector.get_list_of_favorites_books() == [
            "Дюна"
        ]



    def test_delete_book_from_favorites(self):
        collector = BooksCollector()

        collector.add_new_book("Дюна")
        collector.add_book_in_favorites("Дюна")

        collector.delete_book_from_favorites("Дюна")

        assert collector.get_list_of_favorites_books() == []