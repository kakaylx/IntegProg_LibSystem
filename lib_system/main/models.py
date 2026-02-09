from django.db import models
from django.shortcuts import get_object_or_404, redirect

class Library(models.Model):
    lib_id = models.AutoField(primary_key=True)
    lib_name = models.CharField(max_length=300)

    def __str__(self):
        return self.lib_name
    
    class Meta:
        verbose_name_plural = "Libraries"

class Member(models.Model):
    member_id = models.AutoField(primary_key=True)
    fname = models.CharField(max_length=250, verbose_name = "First Name")
    lname = models.CharField(max_length=250, verbose_name= "Last Name")

    def __str__(self):
        return f"{self.fname} {self.lname}"
    
class Author(models.Model):
    author_id = models.AutoField(primary_key=True)
    au_fname = models.CharField(max_length=300, verbose_name="First Name")
    au_lname = models.CharField(max_length=300, verbose_name="Last Name")

    def __str__(self):
        return f"{self.au_fname}, {self.au_lname}"

class Books(models.Model):
    book_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=500)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')

    def __str__(self):
        return self.title
    
class Borrow (models.Model):
    borrow_id = models.AutoField(primary_key=True)
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='borrows')
    book = models.ForeignKey(Books, on_delete=models.CASCADE, related_name='borrows')
    borrow_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.member} borrowed {self.book}"

    class Meta:
        verbose_name_plural = "Borrows"

