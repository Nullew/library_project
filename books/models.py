from django.db import models

class LibraryBook(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    author = models.CharField(max_length=100, verbose_name="Автор")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN")
    available = models.BooleanField(default=True, verbose_name="В наявності")

    class Meta:
        ordering = ['author']
        indexes = [
            models.Index(fields=['isbn']),
        ]
        verbose_name = "Книга в бібліотеці"
        verbose_name_plural = "Книги в бібліотеці"

    def __str__(self):
        return f"{self.title} — {self.author}"