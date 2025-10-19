from rest_framework import serializers
from .models import AudioBook, Author, Book, Category, Edition, Order, Payment, Publisher, Translator,Customer
class BookSerializer(serializers.ModelSerializer):
    class Meta:
       model = Book
       fields = '__all__'


class BookRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class AudioBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = AudioBook
        fields = '__all__'

class AudioBookRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = AudioBook
        fields = '__all__'

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class AuthorRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class TranslatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Translator
        fields = '__all__'

class TranslatorRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Translator
        fields = '__all__'

class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = '__all__'

class PublisherRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = '__all__'

class EditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Edition
        fields = '__all__'

class EditionRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Edition
        fields = '__all__'

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'

class PaymentRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class CategoryRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class OrderRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'

class CustomerRetrieveUpdateDestroySerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'