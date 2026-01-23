from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin


class CityInline(admin.StackedInline):
    model = City
    extra = 0


class DistrictInline(admin.StackedInline):
    model = District
    extra = 0


@admin.register(Region)
class RegionAdmin(TranslationAdmin):
    inlines = [CityInline, DistrictInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(UserProfile)
admin.site.register(City)
admin.site.register(District)
admin.site.register(Review)
admin.site.register(Property)