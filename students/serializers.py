from rest_framework import serializers
from .models import Student, Course, Enrollment


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits."
            )

        if len(value) != 10:
            raise serializers.ValidationError(
                "Phone number must be exactly 10 digits."
            )

        return value


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"

    def validate_credits(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Credits must be between 1 and 5."
            )
        return value


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = "__all__"

    def validate(self, data):
        if Enrollment.objects.filter(
            student=data["student"],
            course=data["course"]
        ).exists():
            raise serializers.ValidationError(
                "This student is already enrolled in this course."
            )

        return data