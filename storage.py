import json
import os
from models import DATA_FILE


def get_data_path():
    return os.path.expanduser(DATA_FILE)


def load_data():
    path = get_data_path()
    if not os.path.exists(path):
        return {'books': [], 'next_id': 1}
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_data(data):
    path = get_data_path()
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_book_by_id(book_id, data):
    for book in data['books']:
        if book['id'] == book_id:
            return book
    return None


def generate_book_id(data):
    book_id = data['next_id']
    data['next_id'] += 1
    return book_id


def add_book(book_data):
    data = load_data()
    book_id = generate_book_id(data)
    book = {
        'id': book_id,
        'title': book_data['title'],
        'author': book_data['author'],
        'total_pages': book_data['total_pages'],
        'category': book_data['category'],
        'status': 'not_started',
        'start_date': None,
        'finish_date': None,
        'rating': None,
        'notes': None,
        'current_pages': 0,
        'progress_history': []
    }
    data['books'].append(book)
    save_data(data)
    return book


def update_book(book_id, updates):
    data = load_data()
    book = get_book_by_id(book_id, data)
    if not book:
        raise ValueError(f"找不到 ID 为 {book_id} 的书")
    book.update(updates)
    save_data(data)
    return book
