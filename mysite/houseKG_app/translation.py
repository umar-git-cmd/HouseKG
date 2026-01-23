from .models import Region, City, District, Property, Review
from modeltranslation.translator import TranslationOptions,register

@register(Region)
class RegionTranslationOptions(TranslationOptions):
    fields = ('region_name',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(District)
class DistrictTranslationOptions(TranslationOptions):
    fields = ('district_name',)

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'property_type')


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)
