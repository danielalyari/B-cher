from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import filters
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend 
from django.http import HttpResponse
from .models import Book, AudioBook, Author, Translator, Publisher, Category, Payment, Order, Customer
from . import serializers

# Book

class BookListCreate(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = serializers.BookSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'author__name', 'category__name']
    filterset_fields = ['category', 'author']
    ordering_fields = ['price', 'title']

class BookRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = serializers.BookRetrieveUpdateDestroySerializer


# AudioBook

class AudioBookListCreate(ListCreateAPIView):
    queryset = AudioBook.objects.all()
    serializer_class = serializers.AudioBookSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'author__name', 'translator__name']
    filterset_fields = ['category', 'author', 'translator']
    ordering_fields = ['price', 'score', 'time']

class AudioBookRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = AudioBook.objects.all()
    serializer_class = serializers.AudioBookRetrieveUpdateDestroySerializer


# Author

class AuthorListCreate(ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = serializers.AuthorSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class AuthorRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = serializers.AuthorRetrieveUpdateDestroySerializer


# Translator

class TranslatorListCreate(ListCreateAPIView):
    queryset = Translator.objects.all()
    serializer_class = serializers.TranslatorSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class TranslatorRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Translator.objects.all()
    serializer_class = serializers.TranslatorRetrieveUpdateDestroySerializer


# Publisher

class PublisherListCreate(ListCreateAPIView):
    queryset = Publisher.objects.all()
    serializer_class = serializers.PublisherSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class PublisherRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Publisher.objects.all()
    serializer_class = serializers.PublisherRetrieveUpdateDestroySerializer


# Category

class CategoryListCreate(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = serializers.CategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class CategoryRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = serializers.CategoryRetrieveUpdateDestroySerializer


# Payment

class PaymentListCreate(ListCreateAPIView):
    queryset = Payment.objects.all()
    serializer_class = serializers.PaymentSerializer

class PaymentRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Payment.objects.all()
    serializer_class = serializers.PaymentRetrieveUpdateDestroySerializer

    def destroy(self, request, *args, **kwargs):
        return Response({"error": "Payments cannot be deleted."}, status=400)


# Order

class OrderListCreate(ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = serializers.OrderSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['customer__name', 'book__title']
    filterset_fields = ['customer', 'book']
    ordering_fields = ['order_date']

class OrderRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = serializers.OrderRetrieveUpdateDestroySerializer


# Customer

class CustomerListCreate(ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = serializers.CustomerSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'email']

class CustomerRetrieveUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    serializer_class = serializers.CustomerRetrieveUpdateDestroySerializer


def home(request):
    return HttpResponse("Welcome to Bücher ")