import django_filters

from .models import Course


class CourseFilter(django_filters.FilterSet):
    id = django_filters.NumberFilter(field_name='id', lookup_expr='exact')
    instructor_id = django_filters.NumberFilter(field_name='instructor_id', lookup_expr='exact')
    title = django_filters.CharFilter(field_name='title', lookup_expr='icontains')

    class Meta:
        model = Course
        fields = ('id', 'title', 'instructor_id')

