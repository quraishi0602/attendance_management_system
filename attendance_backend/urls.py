from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from workers.views import WorkerViewSet, AttendanceViewSet


router = DefaultRouter()
router.register('workers', WorkerViewSet)
router.register('attendance', AttendanceViewSet)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
