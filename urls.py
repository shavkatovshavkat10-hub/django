from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("blogs/<int:pk>", views.blog),
    path("blogs/<int:pk>/edit", views.editblog),
    path("blogs/<int:pk>/delete", views.deleteblog),
]