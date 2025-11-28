from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

from .models import (UserProfile, Category, SubCategory,
                     Course, Lesson, Assignment, Exam, Question,Option, Certificate, Review, Teacher)
from rest_framework import serializers

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','username', 'email', 'password',]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name']

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_name',]

class SubCategorySerializer(serializers.ModelSerializer):
            class Meta:
                model = SubCategory
                fields = ['subcategory_name']


class CategoryDetailSerializer(serializers.ModelSerializer):
    subcategory = SubCategorySerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['id','category_name','subcategory']

class CourseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class CourseListSerializer(serializers.ModelSerializer):
    sub_category = SubCategorySerializer()
    class Meta:
        model = Course
        fields = ['id','sub_category','course_image','course_name','get_avg_rating','get_count_people','price', ]

    def get_avg_rating(self, obj):
        return obj.avg_rating()

    def get_count_people(self, obj):
        return obj.count_people()




class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['content', 'title', 'video_urls']

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileReviewSerializer()
    class Meta:
        model = Review
        fields = ['user', 'rating','comment']


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ['teacher_image','bio']


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = ['id', 'student', 'issued_date', 'certificate_url']

class CourseDetailSerializer(serializers.ModelSerializer):
    lesson = LessonSerializer(many=True, read_only=True)
    review = ReviewSerializer(many=True, read_only=True)
    teacher = TeacherSerializer(many=True, read_only=True)
    certificate = CertificateSerializer(many=True, read_only=True)
    class Meta:
        model = Course
        fields = ['description','get_avg_rating','get_count_people', 'lesson','teacher', 'review' ,'certificate']

    def get_avg_rating(self, obj):
        return obj.avg_rating()

    def get_count_people(self, obj):
        return obj.count_people()



class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = ['title', 'description', 'due_date', 'students']

class ExamListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = ['id', 'title','duration']

class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = ['id', 'option_name', ]

class QuestionSerializer(serializers.ModelSerializer):
    option = OptionSerializer(many=True, read_only=True)
    class Meta:
        model = Question
        fields = ['question_name', 'option']


class ExamDetailSerializer(serializers.ModelSerializer):
    question = QuestionSerializer(many=True, read_only=True)
    class Meta:
        model = Exam
        fields = [ 'question']







