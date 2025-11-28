from .models import (UserProfile, Category, SubCategory,
                     Course, Lesson, Assignment, Exam, Question,Option, Certificate, Review, Teacher)
from modeltranslation.translator import TranslationOptions,register

@register(UserProfile)
class ProductTranslationOptions(TranslationOptions):
    fields = ('role',)

@register(Category)
class ProductTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(SubCategory)
class ProductTranslationOptions(TranslationOptions):
    fields = ('subcategory_name', )

@register(Course)
class ProductTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description', 'level', )

@register(Lesson)
class ProductTranslationOptions(TranslationOptions):
    fields = ('title', 'content')

@register(Assignment)
class ProductTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

@register(Exam)
class ProductTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Question)
class ProductTranslationOptions(TranslationOptions):
    fields = ('question_name',)

@register(Option)
class ProductTranslationOptions(TranslationOptions):
    fields = ('option_name',)

@register(Certificate)
class ProductTranslationOptions(TranslationOptions):
    fields = ()

@register(Review)
class ProductTranslationOptions(TranslationOptions):
    fields = ('comment',)


@register(Teacher)
class ProductTranslationOptions(TranslationOptions):
    fields = ('bio',)