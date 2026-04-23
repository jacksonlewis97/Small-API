from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.books),
    path('book/<int:id>',views.book),
]