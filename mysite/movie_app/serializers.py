from rest_framework import serializers
from .models import (
            UserProfile, Country, Director, Actor,
            Genre, Movie, MovieLanguage, Review,
            Favorite, FavoriteItem)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["username"]


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = "__all__"


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = "__all__"


class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ("id", "full_name")


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ("id", "full_name")


class MovieLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ["id", "movie_language_name", "video"]


class MovieListSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True, read_only=True)
    genre = GenreSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = (
            "id",
            "movie_image",
            "movie_name",
            "created_at",
            "country",
            "genre",
        )

class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()

    class Meta:
        model = Review
        fields = "__all__"


class MovieDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True, read_only=True)
    genre = GenreSerializer(many=True, read_only=True)
    director = DirectorSerializer(many=True, read_only=True)
    actor = ActorSerializer(many=True, read_only=True)
    movie_language = MovieLanguageSerializer(many=True, read_only=True)
    review = ReviewSerializer(read_only=True, many=True)

    class Meta:
        model = Movie
        fields = [
            "id",
            "movie_image",
            "movie_trailer",
            "movie_name",
            "created_at",
            "country",
            "genre",
            "movie_time",
            "director",
            "type_quality",
            "actor",
            "description",
            "movie_language",
            "review",
        ]


class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = "__all__"


class FavoriteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = "__all__"
