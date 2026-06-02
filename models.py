import re
from datetime import datetime

CATEGORIES = ['科幻', '文学', '历史', '社科', '技术', '其他']
MIN_RATING = 1
MAX_RATING = 5
DATE_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}$')
DATA_FILE = '~/.reading_log.json'


def validate_category(category):
    if category not in CATEGORIES:
        raise ValueError(f"类别必须是以下之一: {', '.join(CATEGORIES)}")
    return category


def validate_rating(rating):
    rating = int(rating)
    if rating < MIN_RATING or rating > MAX_RATING:
        raise ValueError(f"评分必须在 {MIN_RATING} 到 {MAX_RATING} 之间")
    return rating


def validate_date(date_str):
    if not DATE_PATTERN.match(date_str):
        raise ValueError("日期格式必须是 YYYY-MM-DD")
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        raise ValueError("日期无效")
    return date_str


def validate_total_pages(pages):
    pages = int(pages)
    if pages <= 0:
        raise ValueError("总页数必须大于0")
    return pages


def validate_progress_pages(pages, total_pages):
    pages = int(pages)
    if pages < 0:
        raise ValueError("阅读页数不能为负数")
    if pages > total_pages:
        raise ValueError(f"阅读页数 {pages} 不能超过总页数 {total_pages}")
    return pages


def calculate_percentage(current_pages, total_pages):
    if total_pages == 0:
        return 0
    return round((current_pages / total_pages) * 100, 1)
