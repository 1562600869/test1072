from datetime import datetime
from storage import load_data, add_book, update_book, get_book_by_id
from models import (
    validate_category, validate_rating, validate_date,
    validate_total_pages, validate_progress_pages,
    calculate_percentage, CATEGORIES
)


def cmd_add(title, author, total_pages, category):
    category = validate_category(category)
    total_pages = validate_total_pages(total_pages)
    book = add_book({
        'title': title,
        'author': author,
        'total_pages': total_pages,
        'category': category
    })
    print(f"已添加书籍: ID={book['id']}, 《{book['title']}》 - {book['author']}")
    print(f"  类别: {book['category']}, 总页数: {book['total_pages']}")


def cmd_start(book_id, date):
    date = validate_date(date)
    book_id = int(book_id)
    book = update_book(book_id, {
        'status': 'reading',
        'start_date': date
    })
    print(f"开始阅读: 《{book['title']}》")
    print(f"  开始日期: {book['start_date']}")


def cmd_progress(book_id, pages, date):
    date = validate_date(date)
    book_id = int(book_id)
    data = load_data()
    book = get_book_by_id(book_id, data)
    if not book:
        raise ValueError(f"找不到 ID 为 {book_id} 的书")
    
    pages = validate_progress_pages(pages, book['total_pages'])
    percentage = calculate_percentage(pages, book['total_pages'])
    
    book['current_pages'] = pages
    book['progress_history'].append({
        'date': date,
        'pages': pages,
        'percentage': percentage
    })
    update_book(book_id, {
        'current_pages': pages,
        'progress_history': book['progress_history']
    })
    print(f"更新进度: 《{book['title']}》")
    print(f"  当前页数: {pages}/{book['total_pages']}, 完成: {percentage}%")


def cmd_finish(book_id, date, rating, notes):
    date = validate_date(date)
    rating = validate_rating(rating)
    book_id = int(book_id)
    
    data = load_data()
    book = get_book_by_id(book_id, data)
    if not book:
        raise ValueError(f"找不到 ID 为 {book_id} 的书")
    
    pages = book['total_pages']
    percentage = calculate_percentage(pages, book['total_pages'])
    book['progress_history'].append({
        'date': date,
        'pages': pages,
        'percentage': percentage
    })
    
    book = update_book(book_id, {
        'status': 'finished',
        'finish_date': date,
        'rating': rating,
        'notes': notes,
        'current_pages': pages,
        'progress_history': book['progress_history']
    })
    print(f"已读完: 《{book['title']}》")
    print(f"  完成日期: {book['finish_date']}, 评分: {book['rating']}/5")
    if book['notes']:
        print(f"  笔记: {book['notes']}")


def cmd_stats():
    data = load_data()
    current_year = datetime.now().year
    
    finished_this_year = []
    reading = []
    category_counts = {cat: 0 for cat in CATEGORIES}
    total_pages_read = 0
    ratings = []
    
    for book in data['books']:
        category_counts[book['category']] += 1
        
        if book['status'] == 'reading':
            reading.append(book)
        elif book['status'] == 'finished':
            if book['finish_date'] and book['finish_date'].startswith(str(current_year)):
                finished_this_year.append(book)
            if book['rating']:
                ratings.append(book['rating'])
            
            if book['progress_history']:
                last_progress = book['progress_history'][-1]
                total_pages_read += last_progress['pages']
    
    for book in reading:
        if book['progress_history']:
            last_progress = book['progress_history'][-1]
            total_pages_read += last_progress['pages']
    
    avg_rating = round(sum(ratings) / len(ratings), 1) if ratings else 0
    
    print(f"=== 阅读统计 ({current_year}年) ===")
    print(f"已读完: {len(finished_this_year)} 本")
    print(f"在读: {len(reading)} 本")
    print(f"总阅读页数: {total_pages_read} 页")
    print(f"平均评分: {avg_rating}/5")
    print("\n各类别数量:")
    for cat, count in category_counts.items():
        print(f"  {cat}: {count} 本")


def cmd_monthly(month):
    if not month or len(month) != 7 or month[4] != '-':
        raise ValueError("月份格式必须是 YYYY-MM")
    year, month_num = month.split('-')
    if not (1 <= int(month_num) <= 12):
        raise ValueError("月份必须在 01-12 之间")
    
    data = load_data()
    finished_books = []
    total_pages = 0
    
    for book in data['books']:
        if book['status'] == 'finished' and book['finish_date'].startswith(month):
            finished_books.append(book)
        
        history = sorted(book['progress_history'], key=lambda r: r['date'])
        month_records = [r for r in history if r['date'].startswith(month)]
        if not month_records:
            continue
        
        prev_records = [r for r in history if r['date'] < month_records[0]['date']]
        baseline = prev_records[-1]['pages'] if prev_records else 0
        
        total_pages += (month_records[0]['pages'] - baseline)
        for i in range(1, len(month_records)):
            total_pages += (month_records[i]['pages'] - month_records[i - 1]['pages'])
    
    print(f"=== {month} 月阅读报告 ===")
    print(f"本月读完: {len(finished_books)} 本")
    for book in finished_books:
        print(f"  - 《{book['title']}》 ({book['author']}) - {book['finish_date']}")
    print(f"\n本月累计阅读: {total_pages} 页")
