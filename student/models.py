from django.db import models

# Create your models here.

class Course(models.Model):

    course_name = models.CharField(max_length=20)

    def __str__(self):
        return self.course_name

    class Meta:

        verbose_name_plural = "course"


class Student(models.Model):

    name = models.CharField(max_length=20)
    roll_number = models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    age = models.IntegerField()
    place = models.CharField(max_length=20)


    def __str__(self):
        return self.name

    class Meta:

        verbose_name_plural = "Student"