from django_filters import FilterSet
from .models import Property


class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            "region": ["exact"],
            "city": ["exact"],
            "area": ["exact"],
            "floor": ["exact"],
            "total_floors": ["exact"],
            "district": ["exact"],
            "property_type": ["exact"],
            "rooms": ["exact"],
            "condition": ["exact"],
            "documents": ["exact"],
            "seller": ["exact"],
            "price": ["gt", "lt"],
            "created_at": ["gt", "lt"]

        }