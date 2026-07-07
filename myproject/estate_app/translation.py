from .models import Property, Region, City
from modeltranslation.translator import TranslationOptions,register

@register(Property)
class RestaurantTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'property_type', 'address', 'area', 'district')


@register(Region)
class RegionTranslationOptions(TranslationOptions):
    fields = ('region_name',)


@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)