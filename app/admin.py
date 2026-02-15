from django.contrib import admin

from . models import Book
from import_export.admin import ImportExportModelAdmin

# Register your models here.
@admin.register(Book)
class BookModelAdmin(ImportExportModelAdmin):
    list_display = ('id', 'name', 'price', 'author', 'description', 'owner', 'highlighted')
