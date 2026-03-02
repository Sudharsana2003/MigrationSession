import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore.settings')
django.setup()

from catalog.models import Author, Book, Review

print("=== AUTHORS ===")
for a in Author.objects.all():
    print(f"  {a.id}. {a.name} ({a.email})")

print("=== BOOKS ===")
for b in Book.objects.select_related('author'):
    print(f"  {b.id}. {b.title} by {b.author.name} | price={b.price} | in_stock={b.in_stock}")

print("=== REVIEWS ===")
for r in Review.objects.select_related('book'):
    print(f"  {r.id}. [{r.rating}/5] {r.reviewer_name} on '{r.book.title}'")
