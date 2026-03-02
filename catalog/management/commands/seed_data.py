"""
Management command: python manage.py seed_data
Populates the database with sample Authors, Books, and Reviews.
"""
from datetime import date
from django.core.management.base import BaseCommand
from catalog.models import Author, Book, Review


class Command(BaseCommand):
    help = "Seed the database with sample bookstore data"

    def handle(self, *args, **kwargs):
        # Authors
        a1 = Author.objects.create(
            name="George Orwell",
            email="orwell@books.com",
            bio="English novelist and critic, famous for dystopian fiction.",
        )
        a2 = Author.objects.create(
            name="J.K. Rowling",
            email="jkr@books.com",
            bio="British author best known for the Harry Potter series.",
        )
        a3 = Author.objects.create(
            name="Frank Herbert",
            email="herbert@books.com",
            bio="American science fiction author, wrote the Dune series.",
        )

        # Books
        b1 = Book.objects.create(
            title="1984",
            author=a1,
            price=9.99,
            published_date=date(1949, 6, 8),
        )
        b2 = Book.objects.create(
            title="Animal Farm",
            author=a1,
            price=7.99,
            published_date=date(1945, 8, 17),
        )
        b3 = Book.objects.create(
            title="Harry Potter and the Philosopher's Stone",
            author=a2,
            price=12.99,
            published_date=date(1997, 6, 26),
        )
        b4 = Book.objects.create(
            title="Dune",
            author=a3,
            price=14.99,
            published_date=date(1965, 8, 1),
            in_stock=False,
        )

        # Reviews
        Review.objects.create(book=b1, reviewer_name="Alice", rating=5, comment="A chilling masterpiece.")
        Review.objects.create(book=b1, reviewer_name="Bob", rating=4, comment="Thought-provoking and dark.")
        Review.objects.create(book=b2, reviewer_name="Charlie", rating=5, comment="Sharp political satire.")
        Review.objects.create(book=b3, reviewer_name="Diana", rating=5, comment="Magical from first page to last!")
        Review.objects.create(book=b4, reviewer_name="Eve", rating=5, comment="The best sci-fi world-building ever.")
        Review.objects.create(book=b4, reviewer_name="Frank", rating=4, comment="Dense but deeply rewarding.")

        self.stdout.write(self.style.SUCCESS(
            f"Seeded: {Author.objects.count()} authors, "
            f"{Book.objects.count()} books, "
            f"{Review.objects.count()} reviews."
        ))
