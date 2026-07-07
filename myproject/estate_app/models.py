from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = PhoneNumberField(region='KG', null=True, blank=True)
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('seller', 'Seller'),
        ('buyer', 'Buyer')
    )
    role = models.CharField(max_length=18, choices=ROLE_CHOICES, default='buyer')
    LANGUAGE_CHOICES = (
        ('en', 'en'),
        ('ru', 'ru'),
        ('kg', 'kg')
    )
    preferred_language = models.CharField(max_length=2, choices=LANGUAGE_CHOICES, default='ru')

    def __str__(self):
        return f"{self.first_name} - {self.last_name} - {self.role}"


class Region(models.Model):
    region_name = models.CharField(max_length=100)

    def __str__(self):
        return self.region_name


class City(models.Model):
    city_name = models.CharField(max_length=100)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='city')

    def __str__(self):
        return self.city_name

class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    property_type = models.CharField(max_length=50)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='property_region')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='property_city')
    address = models.CharField(max_length=300)
    area = models.CharField(max_length=50)
    district = models.CharField(max_length=50)
    price = models.PositiveIntegerField(default=0)
    rooms = models.PositiveSmallIntegerField(default=0)
    floor = models.SmallIntegerField(default=0)
    total_floors = models.PositiveSmallIntegerField(default=0, null=True, blank=True)
    CONDITION_CHOICES = (
        ('new', 'New'),
        ('used', 'Used')
    )
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, default='new')
    documents = models.BooleanField(default=True)
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='property_seller')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.region.region_name} - {self.rooms} - {self.price}"


class Images(models.Model):
    images = models.ImageField(upload_to='images/')
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')


class Review(models.Model):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='review_buyer')
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1,6)], null=True, blank=True)
    comment = models.TextField(null=True, blank=True)


class House(models.Model):
    GrLivArea = models.IntegerField()
    YearBuilt = models.IntegerField()
    GarageCars = models.IntegerField()
    TotalBsmtSF = models.IntegerField()
    FullBath = models.IntegerField()
    OverallQual = models.IntegerField()
    Neighborhood = models.CharField(max_length=50)
    predicted_price = models.FloatField(null=True, blank=True)