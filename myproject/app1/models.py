from django.db import models
from django.utils import timezone

# Create your models here.
class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'draft', "Draft"
        PUBLISHED = 'published', "Published"
        ARCHIVED = "archived", "Archived"
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="posts/")
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.DRAFT)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title