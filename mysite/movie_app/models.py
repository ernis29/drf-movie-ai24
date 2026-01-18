from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from multiselectfield import MultiSelectField


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region="KG", default="+996")
    age = models.PositiveSmallIntegerField(default=0)
    STATUS_CHOICES = (
    ('pro', 'pro'),
    ('simple', 'simple')
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="simple")

class Director(models.Model):
    full_name = models.CharField(max_length=45)
    bio = models.TextField(null=True, blank=True)
    director_image = models.ImageField(upload_to="director_image/")

    def __str__(self):
        return self.full_name


class Actor(models.Model):
    full_name = models.CharField(max_length=45)
    bio = models.TextField(null=True, blank=True)
    actor_image = models.ImageField(upload_to="actor_image/")

    def __str__(self):
        return self.full_name

class Genre(models.Model):
    genre_name = models.CharField(max_length=32)

    def __str__(self):
        return self.genre_name

class Country(models.Model):
    country_name = models.CharField(max_length=32)

    def __str__(self):
        return self.country_name


class Movie(models.Model):
    movie_name = models.CharField(max_length=42)
    movie_image = models.ImageField(upload_to="movie_image/")
    director = models.ManyToManyField(Director)
    actor = models.ManyToManyField(Actor)
    genre = models.ManyToManyField(Genre)
    country = models.ManyToManyField(Country)
    created_at = models.DateField()
    release_date = models.DateField(auto_now_add=True)
    TYPE_CHOICES = (
    ("1080", "1080"),
    ("720", "720"),
    ("480", "480"),
    ("360", "360"),
    )
    type_quality = MultiSelectField(max_length=15, choices=TYPE_CHOICES)
    movie_time = models.PositiveSmallIntegerField(default=0)
    movie_trailer = models.FileField(upload_to="movie_trailers/")
    MOVIE_STATUS = (
    ('pro', "pro"),
    ("simple", "simple"),
    )
    status = models.CharField(max_length=15, choices=MOVIE_STATUS, default="simple")
    description = models.TextField(null=True, blank=True)

   # def get_avg_rating(self):
       # reviews = self.reviews.all()



    def __str__(self):
        return self.movie_name

class MovieLanguage(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="movie_language")
    movie_language_name = models.CharField(max_length=32)
    video = models.FileField(upload_to="movie__video")


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="reviews")
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 11)])
    comment = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Movie: {self.movie}, stars: {self.stars}"


class Favorite(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)


class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)






