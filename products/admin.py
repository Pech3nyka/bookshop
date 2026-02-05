# products/admin.py
from django.contrib import admin
from .models import Book, Genre, Author, Publisher


# Register your models here.
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'publisher', 'price', 'quantity', 'discount')
    list_filter = ('genre', 'author', 'publisher')
    search_fields = ('title', 'author__name', 'isbn', 'description')
    ordering = ('-created_at',)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'biography_preview')
    search_fields = ('name',)
    
    def biography_preview(self, obj):
        if obj.biography:
            return obj.biography[:50] + '...' if len(obj.biography) > 50 else obj.biography
        return "-"
    biography_preview.short_description = "Биография (превью)"


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ('name', 'address_preview')
    search_fields = ('name',)
    
    def address_preview(self, obj):
        if obj.address:
            return obj.address[:50] + '...' if len(obj.address) > 50 else obj.address
        return "-"
    address_preview.short_description = "Адрес (превью)"