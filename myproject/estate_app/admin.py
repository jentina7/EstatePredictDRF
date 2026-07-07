from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin


class ImagesInLines(admin.TabularInline):
    model = Images
    extra = 1

@admin.register(Property)
class PropertyAdmin(TranslationAdmin):
    inlines = [ImagesInLines]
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
admin.site.register(Review)
admin.site.register(Region)
admin.site.register(City)
admin.site.register(House)