from django import forms

from .models import Author, Book

class AuthorForm(forms.ModelForm):

    class Meta:
        model = Author

        fields = [
            "first_name",
            "last_name",
        ]

        labels = {
            "first_name": "Imię",
            "last_name": "Nazwisko",
        }

class BookForm(forms.ModelForm):

    class Meta:
        model = Book

        fields = [
            "title",
            "author",
            "year",
            "category",
            "available",
            "description",
        ]

        labels = {
            "title": "Tytuł",
            "author": "Autor",
            "year": "Rok wydania",
            "category": "Kategoria",
            "available": "Dostępna",
            "description": "Opis",
        }

        widgets = {
            "description": forms.Textarea(
                attrs={
                    "rows": 5,
                }
            ),
        }

        