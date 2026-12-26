from django.urls import path
from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.throttling import AnonRateThrottle
from . import serializers as s
from .models import Department, Event, GalleryImage, Review, Reward, Teacher


class FormThrottle(AnonRateThrottle):
    scope = 'forms'
    rate = '5/min'

    def allow_request(self, request, view):
        return request.method != 'POST' or super().allow_request(request, view)


class Public:
    authentication_classes = []
    permission_classes = [AllowAny]


def listing(qs, serializer):
    return type('List', (Public, generics.ListAPIView), {'queryset': qs, 'serializer_class': serializer}).as_view()


class ApplicationCreate(Public, generics.CreateAPIView):
    serializer_class = s.ApplicationSerializer
    throttle_classes = [FormThrottle]


class Reviews(Public, generics.ListCreateAPIView):
    queryset = Review.objects.filter(is_published=True)
    serializer_class = s.ReviewSerializer
    throttle_classes = [FormThrottle]


urlpatterns = [
    path('departments/', listing(Department.objects.order_by('id'), s.DepartmentSerializer)),
    path('teachers/', listing(Teacher.objects.order_by('order', 'id'), s.TeacherSerializer)),
    path('events/', listing(Event.objects.order_by('id'), s.EventSerializer)),
    path('rewards/', listing(Reward.objects.order_by('order', 'id'), s.RewardSerializer)),
    path('gallery/', listing(GalleryImage.objects.filter(is_published=True).order_by('-created_at'), s.GallerySerializer)),
    path('reviews/', Reviews.as_view()),
    path('applications/', ApplicationCreate.as_view()),
]
