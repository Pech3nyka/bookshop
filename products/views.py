from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Book, Genre, Author, Publisher
from .forms import BookForm


def book_list(request):
    """Список всех книг"""
    books = Book.objects.all()

    # Фильтрация по жанру
    genre_filter = request.GET.get('genre')
    if genre_filter and genre_filter != 'None':
        books = books.filter(genre_id=genre_filter)

    # Поиск по названию, автору, описанию
    search_query = request.GET.get('search', '')
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(isbn__icontains=search_query)
        )

    # Сортировка
    sort_by = request.GET.get('sort', '-created_at')
    if sort_by in ['title', 'price', 'publication_year', '-title', '-price', '-publication_year']:
        books = books.order_by(sort_by)

    # Пагинация
    paginator = Paginator(books, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'genres': Genre.objects.all(),
        'search_query': search_query,
        'selected_genre': genre_filter if genre_filter and genre_filter != 'None' else '',
        'sort_by': sort_by,
    }
    return render(request, 'products/book_list.html', context)


def book_detail(request, pk):
    """Детальная информация о книге"""
    book = get_object_or_404(Book, pk=pk)
    context = {'book': book}
    return render(request, 'products/book_detail.html', context)


def home(request):
    """Главная страница книжного магазина"""
    # Последние книги
    latest_books = Book.objects.order_by('-created_at')[:6]

    # Книги со скидкой
    discounted_books = Book.objects.filter(discount__gt=0).order_by('-discount')[:4]

    context = {
        'latest_books': latest_books,
        'discounted_books': discounted_books,
    }
    return render(request, 'products/home.html', context)


@login_required
@user_passes_test(lambda u: u.is_superuser)
def book_create(request):
    """Создание новой книги"""
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'products/book_form.html', {'form': form})


@login_required
@user_passes_test(lambda u: u.is_superuser)
def book_update(request, pk):
    """Редактирование книги"""
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'products/book_form.html', {'form': form, 'book': book})


@login_required
@user_passes_test(lambda u: u.is_superuser)
def book_delete(request, pk):
    """Удаление книги"""
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'products/book_confirm_delete.html', {'book': book})
