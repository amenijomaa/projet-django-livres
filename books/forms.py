from datetime import date
from django import forms
from .models import Author, Book, Reader


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["last_name", "first_name"]
        labels = {"last_name": "Nom", "first_name": "Prénom"}


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "year", "author"]
        labels = {"title": "Titre", "year": "Année de publication", "author": "Auteur"}


    def clean_year(self):
        year = self.cleaned_data["year"]
        if year > date.today().year:
            raise forms.ValidationError("L'année ne peut pas être dans le futur.")
        return year



class ReaderForm(forms.ModelForm):
    class Meta:
        model = Reader
        fields = ["name", "books"]
        labels = {"name": "Nom", "books": "Livres lus"}
        widgets = {"books": forms.CheckboxSelectMultiple}