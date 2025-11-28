from .models import Course
from django_filters import FilterSet

class CourseFilter(FilterSet):
    class Meta:
        model = Course
        fields = {
            'price': ['lte', 'gte'],
            'level': ['exact'],
        }