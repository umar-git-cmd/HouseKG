from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField



class UserProfile(AbstractUser):
    avatar = models.ImageField(upload_to='avatar_images', null=True, blank=True)
    phone = PhoneNumberField()
    RoleChoices = (
        ('admin', 'Admin'),
        ('seller', 'seller'),
        ('buyer', 'buyer'),
    )
    role = models.CharField(max_length=10,choices=RoleChoices)
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.username}, {self.last_name}'



class Region(models.Model):
    region_name = models.CharField(max_length=50)

    def __str__(self):
        return self.region_name


class City(models.Model):
    city_name = models.CharField(max_length=50)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)

    def __str__(self):
        return self.city_name


class District(models.Model):
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    district_name = models.CharField(max_length=50)

    def __str__(self):
        return self.district_name

class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    PropertyTypeChoices = (
    ('Квартира', 'Квартира'),
    ('Дом', 'Дом'),
    ('Участок', 'Участок'),
    ('Коммерческая недвижимость', 'недвижимость'))
    property_type = models.CharField(max_length=100, choices=PropertyTypeChoices)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='property')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='property')
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    area = models.PositiveSmallIntegerField()
    price = models.PositiveSmallIntegerField()
    rooms = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                         MaxValueValidator(30)],
                                             null=True, blank=True)
    floor = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                         MaxValueValidator(30)],
                                             null=True, blank=True)
    total_floor = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                               MaxValueValidator(30)],
                                                   null=True, blank=True)
    images = models.ImageField(upload_to='property_images', null=True, blank=True)
    document = models.BooleanField(null=True, blank=True)
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.title}, {self.seller}'



class Review(models.Model):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, null=True, blank=True, related_name='reviews')

    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                          MaxValueValidator(5)])
    comment = models.TextField()
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.author}, {self.comment}'

