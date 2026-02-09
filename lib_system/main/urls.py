from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path("libraries/", views.lib_list, name="lib_list"),
    path("authors/", views.author_list, name="author_list"),
    path("books/", views.books_list, name="books_list"),
    path('books/delete/<int:book_id>/', views.delete_book, name='delete_book'),
    path("authors/<int:author_id>/books/", views.books_by_authors, name="books_by_authors"),
    path("members/", views.member_list, name="member_list"),
    path('members/delete/<int:member_id>/', views.delete_member, name='delete_member'),
    path("borrows/", views.borrow_list, name="borrow_list"),
    path("borrow/<int:member_id>/<int:book_id>/", views.borrow_book, name="borrow_book"),
]
