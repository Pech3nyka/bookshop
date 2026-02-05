from django import forms
from .models import Book, Genre, Author, Publisher


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title', 'author', 'genre', 'publisher', 'isbn',
            'publication_year', 'pages', 'price', 'quantity',
            'discount', 'description', 'cover_image'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'publication_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'pages': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'discount': forms.NumberInput(attrs={'class': 'form-control'}),
        }
    
    def clean_isbn(self):
        isbn = self.cleaned_data.get('isbn')
        # Можно добавить проверку формата ISBN
        return isbn
    
    def clean_publication_year(self):
        year = self.cleaned_data.get('publication_year')
        import datetime
        current_year = datetime.datetime.now().year
        if year < 1000 or year > current_year + 1:
            raise forms.ValidationError(f"Год издания должен быть между 1000 и {current_year + 1}")
        return year