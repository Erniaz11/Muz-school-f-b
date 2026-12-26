from rest_framework import serializers
from .models import Application, Department, Event, GalleryImage, Review, Reward, Teacher


def public(model_, names):
    meta = type('Meta', (), {'model': model_, 'fields': names.split()})
    return type(model_.__name__ + 'Serializer', (serializers.ModelSerializer,), {'Meta': meta})


DepartmentSerializer = public(Department, 'id name icon description')
# phone_number преподавателя наружу не отдаём
TeacherSerializer = public(Teacher, 'id full_name photo specialty experience description order')
EventSerializer = public(Event, 'id title day month location image')
RewardSerializer = public(Reward, 'id title image description order')
GallerySerializer = public(GalleryImage, 'id title image caption event_date')


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ['id', 'name', 'phone', 'instrument', 'age', 'application_type', 'message']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'name', 'text', 'rating', 'created_at']
