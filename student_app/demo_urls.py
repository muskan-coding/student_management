"""
URL configuration for student project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .import views
from .import practice_views
from .import fee_demo

# from .views import (
#     ListCreateStudentAPIView,
#     RetrieveUpdateDestroyStudentAPIView,
# )


urlpatterns = [
    path("hello/", views.hello, name="hello"),
    path("csrf/", views.csrf_token, name="csrf-token"),
    path("students/", views.student_list, name="student-list"),
    path("students/<int:student_id>/", views.student_detail,name="student-detail"),
    path("practice/greeting/", practice_views.greeting),
    path("practice/echo/", practice_views.echo),
    path("calculate-fee/", fee_demo.calculate_fee),
    path("practice/booking/", practice_views.check_booking),


    # path("practice/booking/", practice_views.check_booking, name="check-booking"),

    # path("calculate_fee/", fee_demo.calculate_fee, name="calcute-fee"),

    # path("practice/greeting/", practice_views.greeting),
    # path("practice/echo/", practice_views.echo),


    # path("hello/", views.hello, name="hello"),
    # path("csrf/", views.csrf_token, name="csrf-token"),
    # path("students/", views.student_list, name="student-list"),
    # path("students/<int:student_id>/", views.student_detail, name="student-detail"),




    # path('student_list/', views.student_list, name='student_list'),
    # path('student_create/', views.student_create, name='student-create'),



    # path('students/', ListCreateStudentAPIView.as_view(), name='students-list'),
    # path('students/<int:id>/', RetrieveUpdateDestroyStudentAPIView.as_view(), name='product-retrieve'),



    # path("hello/", views.hello, name="hello"),
    # path("greeting/", views.greeting, name="greeting"),
    # path("students/", views.student_filter, name="student_filter"),
    # path("csrf/", views.csrf_token, name="csrf-token"),
    # path("students/<int:student_id>/", views.student_detail,
    #        name="student-detail"),
    # path('stu/', views.stu, name='stu'),
    # path('students/create/', views.student_create, name='student_create'),
    # path("students/<int:student_id>/update/", views.student_update, name="student_update"),
    # path("students/<int:student_id>/delete/", views.student_delete, name="student_delete"),
]