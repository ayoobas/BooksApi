from rest_framework import serializers, generics
from .models import Book
from django.contrib.auth.models import User


class BookSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    class Meta:
        model = Book
        fields = ['id', 'name', 'price', 'author', 'description', 'owner']

class UserSerializer(serializers.ModelSerializer):
    Book = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Book.objects.all()
    )

    class Meta:
        model = User
        fields = ("id", "username", "Book")