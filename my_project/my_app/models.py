from django.db import models
from django.models import User

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True, editable=False, null=True)
    owner = models.ForeignKey(User)

    def __str__(self):
        return self.title
    