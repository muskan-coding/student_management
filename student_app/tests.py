# from django.test import TestCase

# class HelloTests(TestCase):
#     def test_hello(self):
#       response = self.client.get("/student_app/hello/")
#       self.assertEqual(response.status_code, 200)
#       self.assertEqual(response.json()["message"], "Hello Django!")

#     def test_greeting(self):
#           response = self.client.get("/student_app/greeting/")
#           self.assertEqual(response.status_code, 200)
#           self.assertEqual(response.json()["message"], "Hello there! I am Muskan.")


from django.test import Client, TestCase
from .models import Student
class StudentAPITests(TestCase):
      def setUp(self):
          self.student = Student.objects.create(
              name="Aman", age=21, course="BCA"
          )
          self.url = f"/student_app/students/students/{self.student.id}/"
      def test_hello_and_list(self):
          self.assertEqual(self.client.get("/student_app/hello/").status_code, 200)
          response = self.client.get("/student_app/students/?course=BCA")
          self.assertEqual(response.status_code, 200)
          self.assertEqual(response.json()["students"][0]["name"], "Aman")
      def test_create(self):
          response = self.client.post(
              "/student_app/students/create/",
              {"name": "Neha", "age": 22, "course": "BCA"},
              content_type="application/json",
          )
          self.assertEqual(response.status_code, 201)
          self.assertTrue(Student.objects.filter(name="Neha").exists())

      def test_invalid_create(self):
          before = Student.objects.count()
          response = self.client.post(
              "/student_app/students/create/",
              {"name": "Neha", "age": True, "course": "BCA"},
              content_type="application/json",
          )
          self.assertEqual(response.status_code, 400)
          self.assertEqual(Student.objects.count(), before)