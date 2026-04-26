from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, TaskStatusViewSet

router = DefaultRouter()

router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'task-status', TaskStatusViewSet, basename='task-status')

urlpatterns = router.urls