from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:title>", views.entry, name="entry"),
    path("search", views.search, name="search"), #-->when user goes to /search->run views.search
    path("createp", views.create, name="createp"),
    path("editp/<str:title>", views.edit, name="editp"),
    path("randomp",views.random_page, name="randomp"),
    path("delete/<str:title>", views.delete_entry, name="delete")
]


