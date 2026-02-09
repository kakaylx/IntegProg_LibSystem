import datetime
from django.shortcuts import render, get_object_or_404, redirect
from .models import Library, Member, Author, Books, Borrow
from .forms import AuthorForm, BookForm, MemberForm, LibraryForm



def lib_list(request):
    
    form = LibraryForm()

    if request.method == 'POST':
        form = LibraryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lib_list')  

    libraries = Library.objects.all()
    return render(request, 'lib_list.html', {'form': form, 'libraries': libraries})

def author_list(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = AuthorForm()

    authors = Author.objects.all()

    return render(
        request,
        "authors_list.html",
        {
            "authors": authors,
            "form": form
        }
    )



def books_list(request):
    # Handle form submission
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:books_list')  
    else:
        form = BookForm()

 
    book_s = Books.objects.all()

    return render(request, "books_list.html", {"book_s": book_s, "form": form})

def delete_book(request, book_id):
    book = get_object_or_404(Books, pk=book_id)
    book.delete()
    return redirect('main:books_list')

def books_by_authors(request, author_id):
    author = get_object_or_404(Author, author_id=author_id)
    books = author.books.all()
    return render(request, "books_by_authors.html", {"author": author, "books": books})

def member_list(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:member_list') 
    else:
        form = MemberForm()

    members = Member.objects.all()

    return render(request, "member_list.html", {"members": members, "form": form})

def delete_member(request, member_id):
    if request.method == "POST":
        member = get_object_or_404(Member, pk=member_id)
        member.delete()
    return redirect('main:member_list')

def borrow_list(request):
    borrows = Borrow.objects.select_related("member", "book").all()
    members = Member.objects.all()
    books = Books.objects.all()

    return render(request, "borrow_list.html", {
        "borrows": borrows,
        "members": members,
        "books": books
    })



def borrow_book(request):
    if request.method == "POST":
        member_id = request.POST.get("member_id")
        book_id = request.POST.get("book_id")

        if member_id and book_id:
            member = get_object_or_404(Member, member_id=member_id)
            book = get_object_or_404(Books, book_id=book_id)
            Borrow.objects.create(member=member, book=book)

    return redirect("main:borrow_list")
