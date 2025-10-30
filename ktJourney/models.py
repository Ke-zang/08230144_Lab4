from django.db import models

# Create your models here.
class LearningJourney(models.Model):
    title = models.CharField(max_length=100)   #Journey title
    description = models.TextField()           # Description of the journey
    date = models.DateField(auto_now_add=True) # Date of the event

    def __str__(self):
        return self.title


class AboutMe(models.Model):
    name = models.CharField(max_length=50)  # Name  
    email = models.EmailField()             # Email

    def __str__(self):
        return self.name
