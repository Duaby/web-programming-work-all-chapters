import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from .models import Book

@pytest.mark.django_db
def test_create_book():
    client = APIClient()
    url = reverse('api-book-list')  # list-create API URL
    data = {
        'title': 'New Book',
        'author': 'Author Name'
    }
    response = client.post(url, data, format='json')
    assert response.status_code == 201  # Created
    # Check that the book exists in DB
    assert Book.objects.filter(title='New Book', author='Author Name').exists()


@pytest.mark.django_db
def test_get_books():
    client = APIClient()
    # Create some books in DB
    Book.objects.create(title='Book 1', author='Author 1')
    Book.objects.create(title='Book 2', author='Author 2')

    url = reverse('api-book-list')
    response = client.get(url, format='json')
    assert response.status_code == 200
    assert len(response.data) == 2


@pytest.mark.django_db
def test_get_book_detail():
    client = APIClient()
    book = Book.objects.create(title='Detail Book', author='Author D')
    url = reverse('api-book-detail', args=[book.id])
    response = client.get(url, format='json')
    assert response.status_code == 200
    assert response.data['title'] == 'Detail Book'


@pytest.mark.django_db
def test_update_book():
    client = APIClient()
    book = Book.objects.create(title='Old Title', author='Old Author')
    url = reverse('api-book-detail', args=[book.id])
    data = {
        'title': 'Updated Title',
        'author': 'Updated Author'
    }
    response = client.put(url, data, format='json')
    assert response.status_code == 200
    book.refresh_from_db()
    assert book.title == 'Updated Title'
    assert book.author == 'Updated Author'


@pytest.mark.django_db
def test_delete_book():
    client = APIClient()
    book = Book.objects.create(title='To Delete', author='Author X')
    url = reverse('api-book-detail', args=[book.id])
    response = client.delete(url, format='json')
    assert response.status_code == 204
    assert not Book.objects.filter(id=book.id).exists()
