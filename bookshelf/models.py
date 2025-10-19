from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    name= models.CharField(max_length=100,unique=True)
    def __str__(self):
        return self.name
 

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    language = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    
class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    def __str__(self):
        return self.name
    
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    book = models.ForeignKey(Book,on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.customer.name}-{self.book.title}"
    

class Translator(models.Model):
    name = models.CharField(max_length=100)
    biography = models.TextField(null=True, blank=True)
    picture = models.ImageField(null=True,blank=True)
    
    def __str__(self):
        return self.name
    
    
class Publisher(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

class AudioBook(models.Model):
            name = models.CharField(max_length=100)
            category = models.ForeignKey(to=Category, on_delete=models.CASCADE)
            user = models.ForeignKey(to=User, on_delete=models.CASCADE)
            picture = models.ImageField(null=True, blank=True)
            author = models.ForeignKey(to=Author, on_delete=models.CASCADE)
            translator = models.ForeignKey(to=Translator, on_delete=models.CASCADE)
            score = models.PositiveIntegerField(default=0)
            description = models.TextField()
            price = models.PositiveIntegerField()
            time = models.DurationField()
            
    
class Edition(models.Model):
    Format_CHOICES = (
        ('ebook', 'E_Book'),
        ('audiobook', 'Audio_Book'),
        
    )

class Payment(models.Model):
   price = models.DecimalField(max_digits=10, decimal_places=2)
   order = models.OneToOneField(Order, on_delete=models.CASCADE)
   payment_date = models.DateTimeField(auto_now_add=True)
   payment_method = models.CharField(max_length=100)
   status = models.CharField(max_length=100, choices=(('pending','Pending'),('paid','Paid')))
   
    
    
