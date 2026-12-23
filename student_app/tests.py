from django.test import TestCase

class HelloTests(TestCase):
    def test_hello(self):
      response = self.client.get("/student_app/hello/")
      self.assertEqual(response.status_code, 200)
      self.assertEqual(response.json()["message"], "Hello Django!")

    def test_greeting(self):
          response = self.client.get("/student_app/greeting/")
          self.assertEqual(response.status_code, 200)
          self.assertEqual(response.json()["message"], "Hello there! I am Muskan.")