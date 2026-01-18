from django.contrib import admin
from .models import (UserProfile, Director, Actor, Genre,
                     Country, Movie, MovieLanguage, Review, Favorite, FavoriteItem)

class MovieLanguageInline(admin.TabularInline):
    model = MovieLanguage
    extra = 1

class MovieAll(admin.ModelAdmin):
    inlines = [MovieLanguageInline]



admin.site.register(UserProfile)
admin.site.register(Director)
admin.site.register(Actor)
admin.site.register(Genre)
admin.site.register(Country)
admin.site.register(Movie, MovieAll)
admin.site.register(Review)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)





