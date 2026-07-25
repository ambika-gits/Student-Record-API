from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    StudentViewSet,
    CourseViewSet,
    EnrollmentViewSet,
)

router = DefaultRouter()

router.register(
    "students",
    StudentViewSet,
    basename="students",
)

router.register(
    "courses",
    CourseViewSet,
    basename="courses",
)

router.register(
    "enrollments",
    EnrollmentViewSet,
    basename="enrollments",
)

urlpatterns = [
    path("", include(router.urls)),
]