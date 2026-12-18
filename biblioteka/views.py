from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, permission_required

from .models import Author, Book
from .forms import AuthorForm, BookForm

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .permissions import BookAPIPermission
from .serializers import BookSerializer


def home(request):
    context = {
        "books_count": Book.objects.count(),
        "authors_count": Author.objects.count(),
    }

    return render(
        request,
        "biblioteka/home.html",
        context,
    )

@login_required
def book_list(request):
    books = Book.objects.all().order_by(
        "title",
    )

    query = request.GET.get(
        "query",
        "",
    )

    available_filter = request.GET.get(
        "available",
        "",
    )

    if query:
        books = books.filter(
            title__icontains=query,
        )

    if available_filter == "yes":
        books = books.filter(
            available=True,
        )

    elif available_filter == "no":
        books = books.filter(
            available=False,
        )

    context = {
        "books": books,
        "query": query,
        "available_filter": available_filter,
    }

    return render(
        request,
        "biblioteka/book_list.html",
        context,
    )

@login_required
def book_detail(request, book_id):
    book = get_object_or_404(
        Book,
        id=book_id,
    )

    context = {
        "book": book,
    }

    return render(
        request,
        "biblioteka/book_detail.html",
        context,
    )

@login_required
def author_list(request):
    authors = Author.objects.all().order_by(
        "last_name",
        "first_name",
    )

    context = {
        "authors": authors,
    }

    return render(
        request,
        "biblioteka/author_list.html",
        context,
    )


@login_required
def author_detail(request, author_id):
    author = get_object_or_404(
        Author,
        id=author_id,
    )

    context = {
        "author": author,
    }

    return render(
        request,
        "biblioteka/author_detail.html",
        context,
    )


def contact(request):
    return render(
        request,
        "biblioteka/contact.html",
    )


def about(request):
    return render(
        request,
        "biblioteka/about.html",
    )

@login_required
@permission_required(
    "biblioteka.add_book",
    raise_exception=True,
)

@login_required
@permission_required("biblioteka.add_book", raise_exception=True)
def book_add(request):

    if request.method == "POST":
        form = BookForm(
            request.POST,
        )

        if form.is_valid():
            book = form.save()

            return redirect(
                "book_detail",
                book_id=book.id,
            )

    else:
        form = BookForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "biblioteka/book_form.html",
        context,
    )

@login_required
@permission_required("biblioteka.add_author", raise_exception=True)
def author_add(request):

    if request.method == "POST":
        form = AuthorForm(
            request.POST,
        )

        if form.is_valid():
            author = form.save()

            return redirect(
                "author_detail",
                author_id=author.id,
            )

    else:
        form = AuthorForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "biblioteka/author_form.html",
        context,
    )


@login_required
@permission_required("biblioteka.change_book", raise_exception=True)
def book_edit(request, book_id):
    book = get_object_or_404(
        Book,
        id=book_id,
    )

    if request.method == "POST":
        form = BookForm(
            request.POST,
            instance=book,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "book_detail",
                book_id=book.id,
            )

    else:
        form = BookForm(
            instance=book,
        )

    context = {
        "form": form,
        "book": book,
    }

    return render(
        request,
        "biblioteka/book_form.html",
        context,
    )

@login_required
@permission_required("biblioteka.delete_book", raise_exception=True)
def book_delete(request, book_id):
    book = get_object_or_404(
        Book,
        id=book_id,
    )

    if request.method == "POST":
        book.delete()

        return redirect(
            "book_list",
        )

    context = {
        "book": book,
    }

    return render(
        request,
        "biblioteka/book_confirm_delete.html",
        context,
    )

@login_required
@permission_required("biblioteka.change_author", raise_exception=True)
def author_edit(request, author_id):
    author = get_object_or_404(
        Author,
        id=author_id,
    )

    if request.method == "POST":
        form = AuthorForm(
            request.POST,
            instance=author,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "author_detail",
                author_id=author.id,
            )

    else:
        form = AuthorForm(
            instance=author,
        )

    context = {
        "form": form,
        "author": author,
    }

    return render(
        request,
        "biblioteka/author_form.html",
        context,
    )

@login_required
@permission_required(
    ("biblioteka.delete_author", "biblioteka.delete_book"),
    raise_exception=True,
)
def author_delete(request, author_id):
    author = get_object_or_404(
        Author,
        id=author_id,
    )

    if request.method == "POST":
        author.delete()

        return redirect(
            "author_list",
        )

    context = {
        "author": author,
    }

    return render(
        request,
        "biblioteka/author_confirm_delete.html",
        context,
    )

@login_required
@permission_required("auth.add_user", raise_exception=True)
def register(request):

    if request.method == "POST":
        form = UserCreationForm(
            request.POST,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "home",
            )

    else:
        form = UserCreationForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "registration/register.html",
        context,
        
    )


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, BookAPIPermission])
def book_api_list(request):

    if request.method == "GET":
        books = Book.objects.all().order_by(
            "title",
        )

        serializer = BookSerializer(
            books,
            many=True,
        )

        return Response(
            serializer.data,
        )

    serializer = BookSerializer(
        data=request.data,
    )

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST,

        
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def book_api_detail(request, book_id):

    book = get_object_or_404(
        Book,
        id=book_id,
    )

    serializer = BookSerializer(
        book,
    )

    return Response(
        serializer.data,
    )