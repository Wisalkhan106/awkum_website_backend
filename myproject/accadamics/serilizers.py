from rest_framework import serializers
from .models import Department, Program , Faculty , ViceChancler , Chancler

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'


class ProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = Program
        fields = '__all__'

class FaciltySerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = '__all__'

class ChanclerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chancler
        fields = '__all__'

class ViceChanclerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ViceChancler
        fields = '__all__'
