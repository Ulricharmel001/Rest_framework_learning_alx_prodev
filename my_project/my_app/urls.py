from .views import BooklistCreateApiview
from django.urls import path

urlpatterns = [
    path('books/', BooklistCreateApiview.as_view(), name='book-list-create'),
]