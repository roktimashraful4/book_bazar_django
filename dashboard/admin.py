from django.contrib import admin
from .models import Category, Author, Book

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'image', 'description', 'slug')
    prepopulated_fields = {'slug': ('name',)}  

admin.site.register(Author)
admin.site.register(Book)