from django.db import models

# Create your models here.
class Post(models.Model):
    
    author = models.CharField(max_length = 250)
    image = models.ImageField(null = True, blank = True)
    title = models.CharField(max_length = 250)
    content = models.TextField()
    status = models.BooleanField
    category = models.ForeignKey('Category', on_delete = models.SET_NULL, null = True)
    
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)
    published_data = models.DateTimeField()
    
    def __str__(self):
        return self.title
    
class Category(models.Model):
    name = models.CharField(max_length=250)
    
    def __str__(self):
        return self.name