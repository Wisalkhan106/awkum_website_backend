# academics/views.py
from rest_framework import viewsets
from .models import Department, Program , Faculty , Chancler , ViceChancler
from .serilizers import DepartmentSerializer, ProgramSerializer , FaciltySerializer , ViceChanclerSerializer , ChanclerSerializer

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class ProgramViewSet(viewsets.ModelViewSet):
    queryset = Program.objects.all()
    serializer_class = ProgramSerializer

class FacultyViewSet(viewsets.ModelViewSet):
    queryset = Faculty.objects.all()
    serializer_class = FaciltySerializer

class ViceChanclerViewSet(viewsets.ModelViewSet):
    queryset = ViceChancler.objects.all()
    serializer_class = ViceChanclerSerializer

class ChanclerViewSet(viewsets.ModelViewSet):
    queryset = Chancler.objects.all()
    serializer_class = ChanclerSerializer