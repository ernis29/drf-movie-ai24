from django.urls import path , include
from rest_framework import routers
from .views import (
    UserProfileViewSet, DirectorViewSet, ActorViewSet, CountryViewSet,
    GenreViewSet, MovieListViewSet, MovieDetailViewSet, MovieLanguageViewSet,
    ReviewViewSet, FavoriteViewSet, FavoriteItemViewSet
)




router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename="user_profile")
router.register(r'director', DirectorViewSet, basename="director")
router.register(r'actor', ActorViewSet, basename="actor")
router.register(r'country', CountryViewSet, basename="country")
router.register(r'genre', GenreViewSet, basename="genre")
router.register(r'movie_language', MovieLanguageViewSet, basename="movie_language")
router.register(r'review', ReviewViewSet, basename="review")
router.register(r'favorite', FavoriteViewSet, basename="favorite")
router.register(r'favorite_item', FavoriteItemViewSet, basename="favorite_item")


urlpatterns = [
    path("", include(router.urls)),

    path("movie/", MovieListViewSet.as_view(), name="movie-list"),
    path("movie/<int:pk>/", MovieDetailViewSet.as_view(), name="movie-detail")
]




