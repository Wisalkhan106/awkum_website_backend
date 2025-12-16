from django.db import models

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

# Program model
class Program(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='programs')
    title = models.CharField(max_length=100)
    image = models.ImageField( upload_to='programs/',
        blank=True,
        null=True)
    duration = models.CharField(max_length=50)  # e.g., "4 years"
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title
    
class Faculty(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    email = models.EmailField()
    image = models.ImageField(upload_to='faculty/', blank=True, null=True)

class ViceChancler(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    massege = models.CharField(max_length=200)
    email = models.EmailField()
    image = models.ImageField(upload_to='faculty/', blank=True, null=True)

class Chancler(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    massege = models.CharField(max_length=200)
    email = models.EmailField()
    image = models.ImageField(upload_to='faculty/', blank=True, null=True)

