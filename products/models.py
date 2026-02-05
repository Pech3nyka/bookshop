from django.db import models
from django.urls import reverse


class Genre(models.Model):
    """Жанр книги"""
    name = models.CharField(max_length=100, verbose_name="Название")
    
    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"
    
    def __str__(self):
        return self.name


class Author(models.Model):
    """Автор книги"""
    name = models.CharField(max_length=200, verbose_name="Имя автора")
    biography = models.TextField(blank=True, null=True, verbose_name="Биография")
    
    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"
    
    def __str__(self):
        return self.name


class Publisher(models.Model):
    """Издательство"""
    name = models.CharField(max_length=200, verbose_name="Название")
    address = models.TextField(blank=True, null=True, verbose_name="Адрес")
    
    class Meta:
        verbose_name = "Издательство"
        verbose_name_plural = "Издательства"
    
    def __str__(self):
        return self.name


class Book(models.Model):
    """Книга"""
    title = models.CharField(max_length=255, verbose_name="Название книги")
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, verbose_name="Автор")
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, verbose_name="Жанр")
    publisher = models.ForeignKey(Publisher, on_delete=models.SET_NULL, null=True, verbose_name="Издательство")
    isbn = models.CharField(max_length=20, unique=True, verbose_name="ISBN")
    publication_year = models.IntegerField(verbose_name="Год издания")
    pages = models.IntegerField(verbose_name="Количество страниц")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    quantity = models.IntegerField(default=0, verbose_name="Количество в наличии")
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00, verbose_name="Скидка (%)")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    cover_image = models.ImageField(upload_to='book_covers/', blank=True, null=True, verbose_name="Обложка")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")
    
    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('book_detail', args=[str(self.id)])
    
    def get_final_price(self):
        """Получение итоговой цены с учетом скидки"""
        if self.discount > 0:
            return self.price * (1 - self.discount / 100)
        return self.price
    
    def is_available(self):
        """Проверка наличия книги"""
        return self.quantity > 0
    
    def has_big_discount(self):
        """Проверка, есть ли большая скидка (>15%)"""
        return self.discount > 15
