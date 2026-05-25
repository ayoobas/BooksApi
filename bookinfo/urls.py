from django.urls import path
from . import views
 
urlpatterns = [
     path("", views.home),
     path("booklist/",views.viewbooks, name = "viewbooks"),
     path("addbook/",views.addbook, name = "addbook"),
     path("editbook/<int:id>/",views.editbook, name = "editbook"),
     
      #path("editbook/<int:id>/",views.editbook, name = "editbook")
       path("deletebook/<int:id>/", views.deletebook, name = "deletebook"),
 ]
