from rest_framework import serializers

from .models import Book


class BookSerializer(serializers.ModelSerializer):

    author_name = serializers.StringRelatedField(
        source="author",
        read_only=True,
    )

    class Meta:
        model = Book

        fields = [
            "id",
            "title",
            "author",
            "author_name",
            "year",
            "category",
            "available",
            "description",
        ]