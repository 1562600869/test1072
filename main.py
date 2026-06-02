import argparse
import sys
from datetime import datetime
from commands import (
    cmd_add, cmd_start, cmd_progress, cmd_finish,
    cmd_stats, cmd_monthly
)
from models import CATEGORIES


def parse_args():
    parser = argparse.ArgumentParser(description='阅读管理工具 - 管理书单和阅读进度')
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    add_parser = subparsers.add_parser('add', help='添加书籍')
    add_parser.add_argument('title', help='书名')
    add_parser.add_argument('--author', required=True, help='作者')
    add_parser.add_argument('--total-pages', type=int, required=True, help='总页数')
    add_parser.add_argument('--category', required=True, choices=CATEGORIES,
                            help=f'类别: {", ".join(CATEGORIES)}')
    
    start_parser = subparsers.add_parser('start', help='标记开始阅读')
    start_parser.add_argument('book_id', type=int, help='书籍ID')
    start_parser.add_argument('--date', default=datetime.now().strftime('%Y-%m-%d'),
                              help='开始日期 (YYYY-MM-DD)')
    
    progress_parser = subparsers.add_parser('progress', help='更新阅读进度')
    progress_parser.add_argument('book_id', type=int, help='书籍ID')
    progress_parser.add_argument('--pages', type=int, required=True, help='当前读到第几页')
    progress_parser.add_argument('--date', default=datetime.now().strftime('%Y-%m-%d'),
                                 help='更新日期 (YYYY-MM-DD)')
    
    finish_parser = subparsers.add_parser('finish', help='标记读完')
    finish_parser.add_argument('book_id', type=int, help='书籍ID')
    finish_parser.add_argument('--date', default=datetime.now().strftime('%Y-%m-%d'),
                               help='完成日期 (YYYY-MM-DD)')
    finish_parser.add_argument('--rating', type=int, required=True, choices=range(1, 6),
                               help='评分 (1-5)')
    finish_parser.add_argument('--notes', default='', help='读书笔记')
    
    subparsers.add_parser('stats', help='显示阅读统计')
    
    monthly_parser = subparsers.add_parser('monthly', help='某月阅读报告')
    monthly_parser.add_argument('--month', default=datetime.now().strftime('%Y-%m'),
                                help='月份 (YYYY-MM)')
    
    return parser.parse_args()


def main():
    args = parse_args()
    if not args.command:
        print('错误: 请指定命令。使用 -h 查看帮助。')
        sys.exit(1)
    
    try:
        if args.command == 'add':
            cmd_add(args.title, args.author, args.total_pages, args.category)
        elif args.command == 'start':
            cmd_start(args.book_id, args.date)
        elif args.command == 'progress':
            cmd_progress(args.book_id, args.pages, args.date)
        elif args.command == 'finish':
            cmd_finish(args.book_id, args.date, args.rating, args.notes)
        elif args.command == 'stats':
            cmd_stats()
        elif args.command == 'monthly':
            cmd_monthly(args.month)
    except ValueError as e:
        print(f'错误: {e}')
        sys.exit(1)


if __name__ == '__main__':
    main()
