# populate_books.py
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shoe_store.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from django.contrib.auth.models import User, Group
from products.models import Book, Genre, Author, Publisher


def create_groups():
    """Создание групп пользователей"""
    groups = ['Клиенты', 'Менеджеры']
    for group_name in groups:
        Group.objects.get_or_create(name=group_name)
    print("Группы пользователей созданы")


def create_test_users():
    """Создание тестовых пользователей"""
    # Администратор
    admin, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@bookstore.com',
            'first_name': 'Админ',
            'last_name': 'Админович',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin.set_password('admin123')
        admin.save()
        print("Администратор создан: admin/admin123")

    # Менеджер
    manager, created = User.objects.get_or_create(
        username='manager',
        defaults={
            'email': 'manager@bookstore.com',
            'first_name': 'Менеджер',
            'last_name': 'Менеджерович'
        }
    )
    if created:
        manager.set_password('manager123')
        manager.save()
        manager.groups.add(Group.objects.get(name='Менеджеры'))
        print("Менеджер создан: manager/manager123")

    # Клиент
    client, created = User.objects.get_or_create(
        username='client',
        defaults={
            'email': 'client@bookstore.com',
            'first_name': 'Клиент',
            'last_name': 'Клиентович'
        }
    )
    if created:
        client.set_password('client123')
        client.save()
        client.groups.add(Group.objects.get(name='Клиенты'))
        print("Клиент создан: client/client123")


def create_genres():
    """Создание жанров книг"""
    genres = [
        'Роман', 'Детектив', 'Фантастика', 'Фэнтези', 'Научная литература',
        'Поэзия', 'Драма', 'Комедия', 'Биография', 'Исторический роман',
        'Учебная литература', 'Детская литература', 'Приключения', 'Триллер'
    ]
    for genre_name in genres:
        Genre.objects.get_or_create(name=genre_name)
    print("Жанры созданы")


def create_authors():
    """Создание авторов"""
    authors = [
        {'name': 'Лев Толстой', 'biography': 'Русский писатель, философ'},
        {'name': 'Фёдор Достоевский', 'biography': 'Русский писатель, мыслитель'},
        {'name': 'Антон Чехов', 'biography': 'Русский писатель, драматург'},
        {'name': 'Александр Пушкин', 'biography': 'Русский поэт, драматург'},
        {'name': 'Михаил Булгаков', 'biography': 'Русский писатель, драматург'},
        {'name': 'Джордж Оруэлл', 'biography': 'Британский писатель и журналист'},
        {'name': 'Эрнест Хемингуэй', 'biography': 'Американский писатель, журналист'},
        {'name': 'Агата Кристи', 'biography': 'Английская писательница'},
        {'name': 'Стивен Кинг', 'biography': 'Американский писатель'},
        {'name': 'Джоан Роулинг', 'biography': 'Британская писательница'},
    ]
    for author_data in authors:
        Author.objects.get_or_create(
            name=author_data['name'],
            defaults={'biography': author_data['biography']}
        )
    print("Авторы созданы")


def create_publishers():
    """Создание издательств"""
    publishers = [
        {'name': 'Эксмо', 'address': 'г. Москва, ул. Книжная, 1'},
        {'name': 'АСТ', 'address': 'г. Москва, пр. Писателей, 25'},
        {'name': 'Просвещение', 'address': 'г. Москва, ул. Образовательная, 7'},
        {'name': 'Манн, Иванов и Фербер', 'address': 'г. Москва, ул. Бизнес-центр, 3'},
        {'name': 'Penguin Random House', 'address': 'Лондон, Великобритания'},
    ]
    for publisher_data in publishers:
        Publisher.objects.get_or_create(
            name=publisher_data['name'],
            defaults={'address': publisher_data['address']}
        )
    print("Издательства созданы")


def create_books():
    """Создание книг"""
    genres = list(Genre.objects.all())
    authors = list(Author.objects.all())
    publishers = list(Publisher.objects.all())

    books_data = [
        {
            'title': 'Война и мир',
            'author': authors[0],  # Лев Толстой
            'genre': genres[0],    # Роман
            'publisher': publishers[0],
            'isbn': '978-5-17-090458-4',
            'publication_year': 2020,
            'pages': 1300,
            'price': 1500.00,
            'quantity': 25,
            'discount': 10.00,
            'description': 'Роман-эпопея, описывающий события войны с Наполеоном',
        },
        {
            'title': 'Преступление и наказание',
            'author': authors[1],  # Достоевский
            'genre': genres[0],    # Роман
            'publisher': publishers[1],
            'isbn': '978-5-04-103456-7',
            'publication_year': 2021,
            'pages': 672,
            'price': 890.00,
            'quantity': 18,
            'discount': 15.00,
            'description': 'Психологический роман о преступлении и его последствиях',
        },
        {
            'title': 'Мастер и Маргарита',
            'author': authors[4],  # Булгаков
            'genre': genres[3],    # Фэнтези
            'publisher': publishers[0],
            'isbn': '978-5-17-090123-1',
            'publication_year': 2019,
            'pages': 480,
            'price': 750.00,
            'quantity': 0,
            'discount': 5.00,
            'description': 'Мистический роман о дьяволе, посетившем Москву',
        },
        {
            'title': '1984',
            'author': authors[5],  # Оруэлл
            'genre': genres[2],    # Фантастика
            'publisher': publishers[4],
            'isbn': '978-5-17-090789-9',
            'publication_year': 2022,
            'pages': 320,
            'price': 650.00,
            'quantity': 12,
            'discount': 20.00,
            'description': 'Антиутопия о тоталитарном обществе',
        },
        {
            'title': 'Гарри Поттер и философский камень',
            'author': authors[9],  # Роулинг
            'genre': genres[3],    # Фэнтези
            'publisher': publishers[4],
            'isbn': '978-5-389-07435-4',
            'publication_year': 2023,
            'pages': 432,
            'price': 1200.00,
            'quantity': 35,
            'discount': 0.00,
            'description': 'Первая книга серии о юном волшебнике',
        },
    ]

    for book_data in books_data:
        Book.objects.get_or_create(
            isbn=book_data['isbn'],
            defaults=book_data
        )
    print("Книги созданы")


def main():
    """Основная функция"""
    print("=" * 50)
    print("Начало заполнения базы данных книжного магазина...")
    print("=" * 50)
    
    create_groups()
    create_test_users()
    create_genres()
    create_authors()
    create_publishers()
    create_books()
    
    print("=" * 50)
    print("База данных книжного магазина успешно заполнена!")
    print("=" * 50)
    print("\nТестовые пользователи:")
    print("Администратор: admin / admin123")
    print("Менеджер: manager / manager123")
    print("Клиент: client / client123")


if __name__ == '__main__':
    main()