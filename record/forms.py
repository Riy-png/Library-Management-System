from .models import Book
from django.forms import ModelForm, DateInput, Textarea, NumberInput, TextInput, Select

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = '__all__'
        widgets = {
            'published_date': DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'title': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book title'
            }),
            'author': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter author name'
            }),
            'description': Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book description',
                'rows': 4
            }),
            'genre': Select(attrs={
                'class': 'form-select'
            }),
            'isbn': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter ISBN number'
            }),
            'pages': NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Number of pages'
            }),
            'language': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Language'
            }),
            'publisher': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Publisher name'
            }),
            'rating': NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Rating (0-5)',
                'min': '0',
                'max': '5',
                'step': '0.1'
            }),
        }

