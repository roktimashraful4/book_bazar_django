
from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('categories', views.categories, name='categories'),
    path('categories-edit', views.editCategory, name='editCategory'),
    path('categories-delete/<int:id>', views.deleteCategory, name='deleteCategory'),

]
