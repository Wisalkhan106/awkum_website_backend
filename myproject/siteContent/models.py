from django.db import models

# Create your models here.
class VisionMission(models.Model):
    vision = models.TextField()
    mission = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Vision & Mission"
    
class Slider(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='sliders/')
    button_text = models.CharField(max_length=50, blank=True)
    button_link = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title