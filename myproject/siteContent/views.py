from rest_framework import viewsets
from .models import VisionMission , Slider
from .serilizer import VissionSerializer , SliderSerializer


# Create your views here.

class vissionViewSet(viewsets.ModelViewSet):
    queryset = VisionMission.objects.all()
    serializer_class = VissionSerializer

class SliderViewSet(viewsets.ModelViewSet):
    queryset = Slider.objects.all()
    serializer_class = SliderSerializer