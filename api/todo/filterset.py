import django_filters
from .models import task
class todo_filters(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains', label="Title contains")
    description = django_filters.CharFilter(lookup_expr='icontains', label="Description contains")
    order_by=django_filters.OrderingFilter(
        fields=(('title','title_asc'),('-title','-title_desc'),('description','description')),
        field_labels={
            'title':'Title',
            'description':'Description'
        }
    )
    class Meta:
        model = task
        fields = []
        