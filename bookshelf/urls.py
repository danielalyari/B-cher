
from django.urls import path
from . import views


urlpatterns = [
    
   
    # Book
    path('books/', views.BookListCreate.as_view(), name='book-list-create'),
    path('books/<int:pk>/', views.BookRetrieveUpdateDestroy.as_view(), name='book-detail'),

    # AudioBook
    path('audiobooks/', views.AudioBookListCreate.as_view(), name='audiobook-list-create'),
    path('audiobooks/<int:pk>/', views.AudioBookRetrieveUpdateDestroy.as_view(), name='audiobook-detail'),

    # Author
    path('authors/', views.AuthorListCreate.as_view(), name='author-list-create'),
    path('authors/<int:pk>/', views.AuthorRetrieveUpdateDestroy.as_view(), name='author-detail'),

    # Translator
    path('translators/', views.TranslatorListCreate.as_view(), name='translator-list-create'),
    path('translators/<int:pk>/', views.TranslatorRetrieveUpdateDestroy.as_view(), name='translator-detail'),

    # Publisher
    path('publishers/', views.PublisherListCreate.as_view(), name='publisher-list-create'),
    path('publishers/<int:pk>/', views.PublisherRetrieveUpdateDestroy.as_view(), name='publisher-detail'),

    # Category
    path('categories/', views.CategoryListCreate.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', views.CategoryRetrieveUpdateDestroy.as_view(), name='category-detail'),

    # Payment
    path('payments/', views.PaymentListCreate.as_view(), name='payment-list-create'),
    path('payments/<int:pk>/', views.PaymentRetrieveUpdateDestroy.as_view(), name='payment-detail'),

    # Order
    path('orders/', views.OrderListCreate.as_view(), name='order-list-create'),
    path('orders/<int:pk>/', views.OrderRetrieveUpdateDestroy.as_view(), name='order-detail'),

    # Customer
    path('customers/', views.CustomerListCreate.as_view(), name='customer-list-create'),
    path('customers/<int:pk>/', views.CustomerRetrieveUpdateDestroy.as_view(), name='customer-detail'),
]



