from datetime import datetime
import os
from django.db import models
# import user 
# Create your models here.


def category_image_path(instance, filename):
    # Get file extension (e.g., .jpg, .png)
    ext = filename.split('.')[-1]
    
    # Create new filename (unique)
    filename = f"{instance.name.replace(' ', '_').lower()}_{datetime.now().strftime('%Y%m%d%H%M%S')}.{ext}"
    
    # Save in "category/" folder
    return os.path.join('category', filename)


# category Model 
class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to=category_image_path)
    description = models.TextField()
    slug = models.SlugField(unique=True)
    
    # auto create slug 
    def save(self, *args, **kwargs):
        self.slug = self.name.replace(' ', '-').lower()
        super(Category, self).save(*args, **kwargs)
    

    def __str__(self):
        return self.name



# Author Model 
class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    photo = models.ImageField(upload_to='authors/')
    
    def __str__(self):
        return self.name
    

# Book Model, 
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ManyToManyField(Author)
    category = models.ManyToManyField(Category)
    description = models.TextField()
    isbn = models.CharField(max_length=13, unique=True)
    cover_image = models.ImageField(upload_to='books/')
    published_date = models.DateField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    
    def __str__(self):
        return self.title       