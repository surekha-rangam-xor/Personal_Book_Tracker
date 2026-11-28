from django.db import models
from django.contrib.auth.models import User
 
 
class Book(models.Model):
 
    STATUS_CHOICES = [
        ('want_to_read', 'Want to Read'),
        ('reading', 'Currently Reading'),
        ('completed', 'Completed'),
    ]
 
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='books'
    )
 
    title = models.CharField(max_length=200)
 
    author = models.CharField(max_length=150)
 
    notes = models.TextField(blank=True)
 
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='want_to_read'
    )
 
    created_at = models.DateTimeField(auto_now_add=True)
 
    updated_at = models.DateTimeField(auto_now=True)
 
    def __str__(self):
        return self.title

class BookActivity(models.Model):
 
    ACTION_CHOICES = [
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
    ]
 
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
 
    book_title = models.CharField(max_length=200)
 
    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES
    )
 
    timestamp = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return f"{self.book_title} - {self.action}"
