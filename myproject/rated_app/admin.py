from django.contrib import admin
from .models import (UserProfile, Category, SubCategory,
                     Course, Lesson, Assignment, Exam, Question,Option, Certificate, Review, Teacher)
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin

class SubCategoryInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = SubCategory
    extra = 1

@admin.register(Category,)
class CategoryAdmin(TranslationAdmin):
    inlines = [SubCategoryInline]

    class Media:

        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(UserProfile,
                     Course, Lesson, Assignment, Exam, Question,Option, Certificate, Review, Teacher)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



