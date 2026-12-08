from django.shortcuts import render, redirect

from .models import Author, Book, Reader
from .forms import AuthorForm, BookForm, ReaderForm


def index(request):
    books = (
        Book.objects
        .select_related("author")
        .prefetch_related("readers")
        .order_by("title")
    )
    return render(request, "books/index.html", {"books": books})


def authors(request):
    authors = Author.objects.order_by("last_name", "first_name")
    return render(request, "books/authors.html", {"authors": authors})


def readers(request):
    readers = Reader.objects.prefetch_related("books").order_by("name")
    return render(request, "books/readers.html", {"readers": readers})


def author_create(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("books:authors")
    else:
        form = AuthorForm()
    return render(request, "books/author_form.html", {"form": form})


def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("books:index")
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form})


def reader_create(request):
    if request.method == "POST":
        form = ReaderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("books:readers")
    else:
        form = ReaderForm()
    return render(request, "books/reader_form.html", {"form": form})