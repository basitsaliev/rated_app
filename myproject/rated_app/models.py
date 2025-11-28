from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField




class UserProfile(AbstractUser):
    username = models.CharField(max_length=64, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    RoleChoices = (
    ('клиент','клиент' ),
    (' преподаватель',' преподаватель' ),
    ('администратор', 'администратор'),
    )
    role = models.CharField(max_length=34, choices=RoleChoices)
    full_name = models.CharField(max_length=128, blank=True, null=True)
    phone_number = PhoneNumberField(blank=True, null=True)
    prodile_picture = models.ImageField(upload_to='prodile_picture', blank=True, null=True)
    date_registered = models.DateTimeField(auto_now_add=True)



class Category(models.Model):
    category_image = models.ImageField(upload_to="category_image/")
    category_name = models.CharField(max_length=64, unique=True)


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategory')
    subcategory_name = models.CharField(max_length=64, unique=True)

class Course(models.Model):
    course_image = models.ImageField(upload_to="course_image/", blank=True, null=True)
    course_name = models.CharField(max_length=64, unique=True)
    description = models.TextField()
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    LevelChoices = (
    ('начальный', 'начальный'),
    ('средний', 'средний'),
    ('продвинутый', 'продвинутый')
    )
    level = models.CharField(max_length=64, choices=LevelChoices)
    price = models.PositiveSmallIntegerField()
    created_by = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def get_avg_rating(self):
        ratings = self.review.all()
        if ratings.exists():
            return sum([i.rating for i in ratings]) / ratings.count()
        return 0


    def get_count_people(self):
        ratings = self.review.all()
        return ratings.count()



class Lesson(models.Model):
    title  = models.CharField(max_length=64, unique=True)
    video_urls = models.URLField(max_length=255)
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lesson')


class Assignment(models.Model):
    title = models.CharField(max_length=64, unique=True)
    description = models.TextField()
    due_date = models.DateField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    students = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

class Exam(models.Model):
    title = models.CharField(max_length=64, unique=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    duration = models.DurationField()

class Question(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='question')
    question_name = models.CharField(max_length=64, unique=True)
    score = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1,6)], null=True, blank=True)


class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='option')
    option_name = models.CharField(max_length=64, unique=True)
    option_type = models.BooleanField()

class Certificate(models.Model):
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='certificate')
    issued_date = models.DateTimeField(auto_now_add=True)
    certificate_url = models.FileField()


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='review')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,6)], null=True, blank=True)
    comment = models.TextField()


class Teacher(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='teacher')
    bio = models.TextField()
    teacher_image = models.ImageField(upload_to='ticher_image/', blank=True, null=True)





