from django.urls import path, include
from rest_framework import routers
from rest_framework.routers import SimpleRouter

from . import admin
from .views import (UserProfileViewSet, CategoryListAPIView,CategoryDetailAPIView, SubCategoryViewSet,
                    CourseListAPIView, LessonViewSet, AssignmentViewSet, ExamListAPIView,ExamDetailAPIView,
                    QuestionViewSet, OptionViewSet, CertificateViewSet, ReviewCreateAPIView,ReviewEditAPIView,
                    CourseDetailAPIView, TeacherViewSet, CourseViewSet, RegisterView, LoginView, LogoutView)

router =routers.SimpleRouter()
router.register('users', UserProfileViewSet)
router.register('lessons', LessonViewSet)
router.register('assignments', AssignmentViewSet)
router.register('questions', QuestionViewSet)
router.register('options', OptionViewSet)
router.register('certificates', CertificateViewSet)
router.register('teachers', TeacherViewSet)
router.register('dolors', CourseViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('courses/', CourseListAPIView.as_view(), name='course-list'),
    path('courses/<int:pk>/', CourseDetailAPIView.as_view(), name='course-detail'),
    path('category/', CategoryListAPIView.as_view(), name='category-list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('exams/', ExamListAPIView.as_view(), name='exam-list'),
    path('exams/<int:pk>/', ExamDetailAPIView.as_view(), name='exam-detail'),
    path('review/', ReviewCreateAPIView.as_view(), name='review-create'),
    path('review/<int:pk>/', ReviewEditAPIView.as_view(), name='review-edit'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]