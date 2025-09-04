# books/models.py

from django.db import models
from authors.models import Author  # Importa el modelo Author

class Book(models.Model):
    title = models.CharField(max_length=200)
    publication_date = models.DateField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def _str_(self):
        return self.title