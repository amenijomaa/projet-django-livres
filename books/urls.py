from django.urls import path
from . import views

app_name = "books"

urlpatterns = [
    path("", views.index, name="index"),
    path("authors/", views.authors, name="authors"),
    path("readers/", views.readers, name="readers"),
    path("authors/create/", views.author_create, name="author_create"),
    path("books/create/", views.book_create, name="book_create"),
    path("readers/create/", views.reader_create, name="reader_create"),
]