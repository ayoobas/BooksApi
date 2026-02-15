from django.shortcuts import render
from rest_framework import generics,  permissions
from .models import Book
from .serializers import BookSerializer,  UserSerializer
from django.contrib.auth.models import User 

#for create post request and readonly 
class BookList(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
      #This is to allow only authroized users view data
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)
    
    def perform_create(self, serializer): 
          serializer.save(owner=self.request.user)

#for Update, delete , edit
class BookDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    #This is to allow only authroized users to update data
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

#This is for readonly 
class UserList(generics.ListAPIView):  # new
    queryset = User.objects.all()
    serializer_class = UserSerializer

#This is for update
class UserDetail(generics.RetrieveAPIView):  # new
    queryset = User.objects.all()
    serializer_class = UserSerializer