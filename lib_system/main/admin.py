from django.contrib import admin
from .models import Library, Member, Author, Books, Borrow

admin.site.register(Library)
admin.site.register(Member)
admin.site.register(Author)
admin.site.register(Books)
admin.site.register(Borrow)