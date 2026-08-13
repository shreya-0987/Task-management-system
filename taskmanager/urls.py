from django.contrib import admin
from django.urls import path, include
from tasks import views as task_views
from rest_framework import routers
from tasks.api import TaskViewSet

router = routers.DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include((router.urls, 'api'))),
    path('', include('tasks.urls')),
]
