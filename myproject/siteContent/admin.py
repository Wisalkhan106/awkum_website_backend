from django.contrib import admin
from .models import VisionMission, Slider

@admin.register(VisionMission)
class VisionMissionAdmin(admin.ModelAdmin):
    list_display = ('updated_at',)

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'order')
    list_filter = ('is_active',)