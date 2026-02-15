from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from app import views

urlpatterns = [
    path("books/", views.BookList.as_view() ,name="BookList"),
    path("books/<int:pk>/", views.BookDetail.as_view() ),
    path("users/", views.UserList.as_view(), name = "UserList"),  # new
    path("users/<int:pk>/", views.UserDetail.as_view()),  # new
    #To create on single end point
    path("", views.api_root),
]

urlpatterns = format_suffix_patterns(urlpatterns)