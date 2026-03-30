from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import OrderingFilter, SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Course
from .serializers import CourseSerializer
from .events import send_course_created_event
from .filters import CourseFilter


class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [AllowAny]  # ✅ ADD THIS

    # Search: /api/courses/?search=python
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    search_fields = ('title', 'description')
    filterset_class = CourseFilter

    # Ordering: /api/courses/?ordering=created_at or ?ordering=-created_at
    ordering_fields = ('created_at', 'title', 'instructor_id')
    ordering = ('-created_at',)

    def perform_create(self, serializer):
        course = serializer.save()
        send_course_created_event(course)