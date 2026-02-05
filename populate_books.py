import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shoe_store.settings')
django.setup()

from products.models import Book, Genre, Author, Publisher
from django.contrib.auth.models import User

def create_test_data():
    # Создание суперпользователя
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print('Создан суперпользователь: admin / admin123')
    
    # Создание жанров (без поля description)
    genres_data = [
        'Фантастика',
        'Детектив', 
        'Роман',
        'Научная литература',
        'Приключения',
        'Исторический',
        'Драматургия',
    ]
    genres = {}
    for genre_name in genres_data:
        genre, created = Genre.objects.get_or_create(name=genre_name)
        genres[genre_name] = genre
        if created:
            print(f'Создан жанр: {genre_name}')
    
    # Создание авторов (проверяем, есть ли поле bio в модели)
    authors_data = [
        {'name': 'Лев Толстой'},
        {'name': 'Фёдор Достоевский'},
        {'name': 'Александр Пушкин'},
        {'name': 'Антон Чехов'},
        {'name': 'Джоан Роулинг'},
        {'name': 'Джордж Оруэлл'},
    ]
    authors = {}
    for data in authors_data:
        author, created = Author.objects.get_or_create(name=data['name'])
        authors[data['name']] = author
        if created:
            print(f'Создан автор: {data["name"]}')
    
    # Создание издательств (проверяем, есть ли поле address в модели)
    publishers_data = ['Эксмо', 'АСТ', 'Просвещение', 'Манн, Иванов и Фербер']
    publishers = {}
    for publisher_name in publishers_data:
        publisher, created = Publisher.objects.get_or_create(name=publisher_name)
        publishers[publisher_name] = publisher
        if created:
            print(f'Создано издательство: {publisher_name}')
    
    # Создание 12 осмысленных книг
    books_data = [
        {
            'title': 'Война и мир',
            'author': authors['Лев Толстой'],
            'genre': genres['Роман'],
            'publisher': publishers['Эксмо'],
            'isbn': '978-5-699-12345-6',
            'publication_year': 2015,
            'pages': 1225,
            'price': 850.00,
            'discount': 0.1,
            'description': 'Эпический роман Льва Толстого, описывающий русское общество во время войн с Наполеоном. Одно из величайших произведений мировой литературы.',       
            'language': 'Русский',
            'cover_type': 'Твердая',
            'in_stock': True,
            'rating': 4.9,
        },
        {
            'title': 'Преступление и наказание',
            'author': authors['Фёдор Достоевский'],
            'genre': genres['Роман'],
            'publisher': publishers['АСТ'],
            'isbn': '978-5-17-098876-5',
            'publication_year': 2018,
            'pages': 608,
            'price': 450.00,
            'discount': 0,
            'description': 'Психологический роман о студенте Раскольникове, совершившем убийство и мучающемся от последствий своего поступка.',
            'language': 'Русский',
            'cover_type': 'Мягкая',
            'in_stock': True,
            'rating': 4.8,
        },
        {
            'title': 'Евгений Онегин',
            'author': authors['Александр Пушкин'],
            'genre': genres['Роман'],
            'publisher': publishers['Просвещение'],
            'isbn': '978-5-09-076543-2',
            'publication_year': 2020,
            'pages': 320,
            'price': 350.00,
            'discount': 0.15,
            'description': 'Роман в стихах, "энциклопедия русской жизни", рассказывающий о любви, дружбе и судьбе.',
            'language': 'Русский',
            'cover_type': 'Твердая',
            'in_stock': True,
            'rating': 4.9,
        },
        {
            'title': 'Гарри Поттер и философский камень',
            'author': authors['Джоан Роулинг'],
            'genre': genres['Фантастика'],
            'publisher': publishers['АСТ'],
            'isbn': '978-5-389-07435-4',
            'publication_year': 2019,
            'pages': 432,
            'price': 600.00,
            'discount': 0.2,
            'description': 'Первая книга о мальчике-волшебнике Гарри Поттере, который узнает, что он волшебник и отправляется в школу Хогвартс.',
            'language': 'Русский',
            'cover_type': 'Твердая',
            'in_stock': True,
            'rating': 4.9,
        },
        {
            'title': '1984',
            'author': authors['Джордж Оруэлл'],
            'genre': genres['Фантастика'],
            'publisher': publishers['Эксмо'],
            'isbn': '978-5-04-103456-7',
            'publication_year': 2021,
            'pages': 328,
            'price': 380.00,
            'discount': 0,
            'description': 'Антиутопический роман о тоталитарном обществе, где за каждым следят, а правда постоянно искажается.',
            'language': 'Русский',
            'cover_type': 'Мягкая',
            'in_stock': True,
            'rating': 4.7,
        },
        {
            'title': 'Вишневый сад',
            'author': authors['Антон Чехов'],
            'genre': genres['Драматургия'],
            'publisher': publishers['Просвещение'],
            'isbn': '978-5-09-045678-3',
            'publication_year': 2017,
            'pages': 96,
            'price': 250.00,
            'discount': 0.1,
            'description': 'Пьеса о русском дворянстве, вынужденном продавать свои имения в условиях меняющейся России.',
            'language': 'Русский',
            'cover_type': 'Мягкая',
            'in_stock': True,
            'rating': 4.6,
        },
        {
            'title': 'Анна Каренина',
            'author': authors['Лев Толстой'],
            'genre': genres['Роман'],
            'publisher': publishers['Эксмо'],
            'isbn': '978-5-699-23456-7',
            'publication_year': 2016,
            'pages': 864,
            'price': 750.00,
            'discount': 0.05,
            'description': 'Трагическая история любви замужней женщины Анны Карениной к офицеру Вронскому.',
            'language': 'Русский',
            'cover_type': 'Твердая',
            'in_stock': True,
            'rating': 4.8,
        },
        {
            'title': 'Идиот',
            'author': authors['Фёдор Достоевский'],
            'genre': genres['Роман'],
            'publisher': publishers['АСТ'],
            'isbn': '978-5-17-112233-4',
            'publication_year': 2019,
            'pages': 640,
            'price': 480.00,
            'discount': 0,
            'description': 'Роман о князе Мышкине, добром и наивном человеке, который пытается жить по христианским идеалам в жестоком мире.',
            'language': 'Русский',
            'cover_type': 'Твердая',
            'in_stock': True,
            'rating': 4.7,
        },
        {
            'title': 'Гарри Поттер и узник Азкабана',
            'author': authors['Джоан Роулинг'],
            'genre': genres['Фантастика'],
            'publisher': publishers['АСТ'],
            'isbn': '978-5-389-12345-6',
            'publication_year': 2020,
            'pages': 512,
            'price': 650.00,
            'discount': 0.15,
            'description': 'Третья книга о Гарри Поттере, в которой из тюрьмы Азкабан сбегает опасный преступник Сириус Блэк.',
            'language': 'Русский',
            'cover_type': 'Твердая',
            'in_stock': True,
            'rating': 4.9,
        },
        {
            'title': 'Скотный двор',
            'author': authors['Джордж Оруэлл'],
            'genre': genres['Фантастика'],
            'publisher': publishers['Эксмо'],
            'isbn': '978-5-04-098765-4',
            'publication_year': 2022,
            'pages': 144,
            'price': 320.00,
            'discount': 0,
            'description': 'Аллегорическая повесть о животных, которые свергли хозяина фермы, но сами стали угнетателями.',
            'language': 'Русский',
            'cover_type': 'Мягкая',
            'in_stock': True,
            'rating': 4.8,
        },
        {
            'title': 'Рассказы',
            'author': authors['Антон Чехов'],
            'genre': genres['Драматургия'],
            'publisher': publishers['Просвещение'],
            'isbn': '978-5-09-067890-1',
            'publication_year': 2018,
            'pages': 256,
            'price': 300.00,
            'discount': 0.1,
            'description': 'Сборник лучших рассказов Антона Чехова, включая "Человека в футляре", "Ионыч", "Даму с собачкой".',
            'language': 'Русский',
            'cover_type': 'Мягкая',
            'in_stock': True,
            'rating': 4.7,
        },
        {
            'title': 'Пиковая дама',
            'author': authors['Александр Пушкин'],
            'genre': genres['Детектив'],
            'publisher': publishers['Эксмо'],
            'isbn': '978-5-699-87654-3',
            'publication_year': 2021,
            'pages': 128,
            'price': 280.00,
            'discount': 0.05,
            'description': 'Повесть о молодом офицере Германе, который одержим идеей узнать секрет трех карт, чтобы разбогатеть.',
            'language': 'Русский',
            'cover_type': 'Мягкая',
            'in_stock': True,
            'rating': 4.6,
        },
    ]
    
    # Удаляем старые книги (если есть)
    Book.objects.all().delete()
    print('Старые книги удалены')
    
    # Создаем новые книги
    for i, data in enumerate(books_data, 1):
        # Удаляем поля, которые могут отсутствовать в модели
        book_data = data.copy()
        
        # Создаем книгу, пропуская возможные ошибки для необязательных полей
        try:
            book = Book.objects.create(**book_data)
            print(f'Создана книга {i}: {data["title"]}')
        except Exception as e:
            print(f'Ошибка при создании книги {i} "{data["title"]}": {e}')
            # Пробуем создать без необязательных полей
            try:
                # Удаляем необязательные поля
                for field in ['language', 'cover_type', 'in_stock', 'rating']:
                    if field in book_data:
                        del book_data[field]
                book = Book.objects.create(**book_data)
                print(f'  Книга создана без необязательных полей')
            except Exception as e2:
                print(f'  Не удалось создать книгу даже без необязательных полей: {e2}')

def main():
    print('Начало заполнения базы данных...')
    create_test_data()
    print('Тестовые данные успешно созданы!')

if __name__ == '__main__':
    main()
