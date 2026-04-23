from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Book, Author

def books(request):
    book_list = []

    for book in Book.objects.all():
        book_dict = {
            "title":book.title,
            "author": {
                "first_name": book.author.first_name,"last_name":book.author.last_name
            },
            "genre":book.genre,
            "pages":book.pages
        }
        book_list.append(book_dict)

    return JsonResponse({"books":book_list})

def book(request, id):
    book = get_object_or_404(Book, pk=id)
    data = {
            "title":book.title,
            "author": {
                "first_name": book.author.first_name,"last_name":book.author.last_name
            },
            "genre":book.genre,
            "pages":book.pages
        }

    return JsonResponse(data)

