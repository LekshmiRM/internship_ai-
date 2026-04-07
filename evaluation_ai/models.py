from django.contrib.auth.models import User
from django.db import models
from django.db import models



ROLE_CHOICES = [
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    ]


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
 #user = models.OneToOneField(User, on_delete=models.CASCADE)
#role = models.CharField(max_length=10, choices=ROLE_CHOICES)

class Question(models.Model):
    question_text = models.TextField()
    sample_answer = models.TextField()

    def __str__(self):
        return self.question_text

class Submission(models.Model):
    student_name = models.CharField(max_length=100)
    question = models.TextField()
    sample_answer = models.TextField()
    student_answer = models.TextField()
    marks = models.IntegerField(null=True, blank=True)
    feedback = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Submission for {self.question.id}"
# Create your models here.

