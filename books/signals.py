from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Book, BookActivity
from django.core.cache import cache
 
 
@receiver(post_save, sender=Book)
def book_saved(sender, instance, created, **kwargs):
 
    if created:
        action = 'created'
    else:
        action = 'updated'
 
    BookActivity.objects.create(
        user=instance.user,
        book_title=instance.title,
        action=action
    )

    cache.delete(f'book_summary_user_{instance.user_id}')
 
@receiver(post_delete, sender=Book)
def book_deleted(sender, instance, **kwargs):
 
    BookActivity.objects.create(
        user=instance.user,
        book_title=instance.title,
        action='deleted'
    )

    cache.delete(f'book_summary_user_{instance.user_id}')