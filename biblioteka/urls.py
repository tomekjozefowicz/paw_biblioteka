from django.urls import path

from . import views


urlpatterns = [
    path(
        "",
        views.home,
        name="home",
    ),

    path(
        "books/",
        views.book_list,
        name="book_list",
    ),

    path(
        "books/add/",
        views.book_add,
        name="book_add",
    ),

    path(
        "books/<int:book_id>/",
        views.book_detail,
        name="book_detail",
    ),

    path(
        "authors/",
        views.author_list,
        name="author_list",
    ),

    path(
        "authors/add/",
        views.author_add,
        name="author_add",
    ),

    path(
        "authors/<int:author_id>/",
        views.author_detail,
        name="author_detail",
    ),

    path(
        "contact/",
        views.contact,
        name="contact",
    ),

    path(
        "about/",
        views.about,
        name="about",
    ),
]