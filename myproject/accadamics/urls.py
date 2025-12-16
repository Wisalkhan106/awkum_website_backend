from rest_framework.routers import DefaultRouter
from .views import DepartmentViewSet, ProgramViewSet ,FacultyViewSet , ViceChanclerViewSet , ChanclerViewSet 

router = DefaultRouter()
router.register('departments', DepartmentViewSet)
router.register('programs', ProgramViewSet)
router.register('faculty', FacultyViewSet)
router.register('vicechancler', ViceChanclerViewSet)
router.register('chanler', ChanclerViewSet)

urlpatterns = router.urls
