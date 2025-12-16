from rest_framework import viewsets
from .models import News
from .serilizer import NewsSerializer


# Create your views here.

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = News.objects.all()
    serializer_class = NewsSerializer