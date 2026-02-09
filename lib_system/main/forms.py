from django import forms
from .models import Author, Books, Member, Library

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['au_fname', 'au_lname']

class BookForm(forms.ModelForm):
    class Meta:
        model = Books
        fields = ['title', 'author']


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['fname', 'lname']

class LibraryForm(forms.ModelForm):
    class Meta:
        model = Library
        fields = ['lib_name']
        labels = {'lib_name': 'Library Name' }
