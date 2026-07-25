from rest_framework import viewsets
from .models import Student, Course, Enrollment
from .serializers import (
    StudentSerializer,
    CourseSerializer,
    EnrollmentSerializer,
)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    search_fields = ["first_name", "last_name", "email"]
    filterset_fields = ["gender"]
    ordering_fields = [
        "first_name",
        "last_name",
        "created_at",
    ]


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    search_fields = ["course_name", "course_code"]
    filterset_fields = ["credits"]
    ordering_fields = [
        "course_name",
        "credits",
    ]


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

    filterset_fields = [
        "status",
        "course",
        "student",
    ]