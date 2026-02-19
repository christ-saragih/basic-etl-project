import requests

query = "Data Engineering"
url = f"https://openlibrary.org/search.json?q={query.replace(' ', '+')}"

response = requests.get(url)

data = response.json()

books = []

for book in data['docs'][:10]:
    # print(f"Title: {book.get('title', 'N/A')}")
    # print(f"Author: {book.get('author_name', ['N/A'])[0] if book.get('author_name') else 'N/A'}")
    # print(f"Authors: {', '.join(book.get('author_name', ['N/A']))}")
    # print(f"First Published: {book.get('first_publish_year', 'N/A')}")
    # print("=" * 40)

    books.append({
        "title": book.get('title', 'N/A'),
        "authors": ', '.join(book.get('author_name', ['N/A'])),
        "first_publish_year": book.get('first_publish_year', 'N/A')
    })

print(books)
print("=" * 40)

for book in books:
    print(book)
    print("=" * 40)
