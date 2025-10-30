from django.shortcuts import render
from .models import LearningJourney, AboutMe

# Create your views here.
def index(request):
    journeys = LearningJourney.objects.all()
    return render(request, 'index.html', {'journeys': journeys})

def aboutMe(request):
    about = AboutMe.objects.first()
    return render(request, 'aboutMe.html', {'about': about})