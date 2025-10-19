"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from library.views import book_list, BookListCreateAPI, BookDetailAPI

urlpatterns = [
      path("", book_list, name="home"),
    # Admin
    path("admin/", admin.site.urls),

    # Website view
    path("books/", book_list, name="book-list"),

    # API views
    path("api/books/", BookListCreateAPI.as_view(), name="api-book-list"),
    path("api/books/<int:pk>/", BookDetailAPI.as_view(), name="api-book-detail"),
]

