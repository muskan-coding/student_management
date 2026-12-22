from django.db import models

class Student(models.Model):
      name = models.CharField(max_length=100)
      age = models.PositiveIntegerField()
      course = models.CharField(max_length=100)
      def __str__(self):
          return self.name

class Teacher(models.Model):
  name = models.CharField(max_length=100)
  branch = models.CharField(max_length=100)
  def __str__(self):
      return self.name