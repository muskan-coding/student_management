from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.http import require_GET
from rest_framework import status
from rest_framework.decorators import (
    api_view, parser_classes, permission_classes,
)
from rest_framework.parsers import JSONParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Student
from .serializer import StudentSerializer

@require_GET
def hello(request):
    return JsonResponse({"message": "Hello Django!"})

@require_GET
def csrf_token(request):
    return JsonResponse({"csrfToken": get_token(request)})

@api_view(["GET", "POST"])
@permission_classes([AllowAny])
@parser_classes([JSONParser])
def student_list(request):
    if request.method == "GET":
        rows = Student.objects.order_by("id")
        course = request.query_params.get("course", "").strip()
        name = request.query_params.get("name", "").strip()
        if course:
            rows = rows.filter(course__iexact=course)
        if name:
            rows = rows.filter(name__icontains=name)
        serializer = StudentSerializer(rows, many=True)
        return Response({"students": serializer.data})
    serializer = StudentSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(
        serializer.data, status=status.HTTP_201_CREATED
    )

@api_view(["GET", "PUT", "PATCH", "DELETE"])
@permission_classes([AllowAny])
@parser_classes([JSONParser])
def student_detail(request, student_id):
    student = Student.objects.filter(id=student_id).first()
    if student is None:
        return Response(
            {"error": "Student not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        return Response(StudentSerializer(student).data)
    if request.method == "DELETE":
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    serializer = StudentSerializer(
        student, data=request.data,
        partial=(request.method == "PATCH")
    )
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)







# from django.http import JsonResponse
# from django.middleware.csrf import get_token
# from django.views.decorators.http import require_GET

# from rest_framework import status
# from rest_framework.decorators import (
#     api_view, parser_classes, permission_classes,
# )
# from rest_framework.parsers import JSONParser
# from rest_framework.permissions import AllowAny
# from rest_framework.response import Response

# from .models import Student
# from .practice_serializer import StudentSerializer


# @require_GET
# def hello(request):
#     return JsonResponse({"message": "Hello Django!"})


# @require_GET
# def csrf_token(request):
#     return JsonResponse({"csrfToken": get_token(request)})



# @api_view(["GET", "POST"])
# @permission_classes([AllowAny])
# @parser_classes([JSONParser])
# def student_list(request):

#     if request.method == "GET":
#         rows = Student.objects.order_by("id")

#         course = request.query_params.get("course", "").strip()
#         name = request.query_params.get("name", "").strip()

#         if course:
#             rows = rows.filter(course__iexact=course)

#         if name:
#             rows = rows.filter(name__icontains=name)

#         serializer = StudentSerializer(rows, many=True)

#         return Response({"students": serializer.data})

#     serializer = StudentSerializer(data=request.data)
#     serializer.is_valid(raise_exception=True)
#     serializer.save()

#     return Response(
#         serializer.data,
#         status=status.HTTP_201_CREATED
#     )


# @api_view(["GET", "PUT", "PATCH", "DELETE"])
# @permission_classes([AllowAny])
# @parser_classes([JSONParser])
# def student_detail(request, student_id):

#     student = Student.objects.filter(id=student_id).first()

#     if student is None:
#         return Response(
#             {"error": "Student not found"},
#             status=status.HTTP_404_NOT_FOUND
#         )

#     if request.method == "GET":
#         return Response(StudentSerializer(student).data)

#     if request.method == "DELETE":
#         student.delete()

#         return Response(
#             status=status.HTTP_204_NO_CONTENT
#         )

#     serializer = StudentSerializer(
#         student,
#         data=request.data,
#         partial=(request.method == "PATCH")
#     )

#     serializer.is_valid(raise_exception=True)
#     serializer.save()

#     return Response(serializer.data)






# # import json
# # from django.http import JsonResponse
# # from django.views.decorators.csrf import csrf_exempt
# # from django.views.decorators.http import require_GET
# # from django.middleware.csrf import get_token

# from .models import Student
# from .serializer import StudentSerializer
# from rest_framework.generics import(
#     ListCreateAPIView,
#     RetrieveUpdateDestroyAPIView,
# )
# from rest_framework.decorators import api_view
# from rest_framework.response import Response

# @api_view(["GET"])
# def student_list(request):
#       students = Student.objects.all()
#       serializer = StudentSerializer(students, many=True)
#       return Response({"students": serializer.data})

# @api_view(["POST"])
# def student_create(request):
#     serializer = StudentSerializer(data=request.data)
#     if serializer.is_valid():
#       student = serializer.save()
#       return Response(serializer.data, status=201)
#     return Response(serializer.errors, status=400)


# class ListCreateStudentAPIView(ListCreateAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer

# class RetrieveUpdateDestroyStudentAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     lookup_field = 'id'




# @require_GET
# def hello(request):
#     return JsonResponse({"message": "Hello Django!"})

# def greeting(request):
#     return JsonResponse({"message": "Hello there! I am Muskan."})

# @require_GET
# def csrf_token(request):
#       return JsonResponse({"csrfToken": get_token(request)})

# @require_GET
# def student_list(request):
#       students = list(Student.objects.order_by("id").values(
#           "id", "name", "age", "course"
#       ))
#       return JsonResponse({"students": students})

# @require_GET
# def student_detail(request, student_id):
#       student = Student.objects.filter(id=student_id).values(
#           "id", "name", "age", "course"
#       ).first()
#       if student is None:
#           return JsonResponse({"error": "Student not found"}, status=404)
#       return JsonResponse(student)

# @csrf_exempt
# def stu(request):
#     if request.method == 'POST':
#         data = json.loads(request.body)
#         student = Student.objects.create(
#             name=data['name'],
#             age=data['age'],
#             course=data['course']
#         )
#         return JsonResponse({
#             'message': 'Student created successfully!',
#             'id': student.id,
#             'name': student.name,
#             'age': student.age,
#             'course': student.course
#         }, status=201)
#     elif request.method == 'GET':
#         students = Student.objects.all()
#         data = list(students.values())
#         return JsonResponse(data, safe=False)
#     return JsonResponse({'error': 'Method not allowed'}, status=405)

# @csrf_exempt
# def student_filter(request):
#     course = request.GET.get("course", "").strip()
#     name = request.GET.get("name", "").strip()
#     age = request.GET.get("age", "").strip()

#     students = Student.objects.order_by("id")

#     if course:
#         students = students.filter(course__iexact=course)
#     if name:
#         students = students.filter(name__icontains=name)
#     if age:
#         students = students.filter(age__icontains=age)

#     student_data = list(
#         students.values("id", "name", "course", "age")
#     )
#     return JsonResponse({"students": student_data})


# @csrf_exempt
# def student_create(request):
#     data = json.loads(request.body)
#     name = data["name"]
#     age = data["age"]
#     course = data["course"]

#     if isinstance(age, bool) or not isinstance(age, int) or age<0:
#             return JsonResponse({"error": "Invalid age"}, status=400)
    
#     student = Student.objects.create(
#         name=name,
#         age=age,
#         course=course
#     )
#     response_data = {
#         "id": student.id,
#         "name": student.name,
#         "age": student.age,
#         "course": student.course
#     }

#     return JsonResponse({
#         "message": "Student data received successfully",
#         "name": name,
#         "age": age,
#         "course": course
#     }, status=201)

# @csrf_exempt
# def student_update(request, student_id):

#     if request.method not in ["PUT", "PATCH"]:
#         return JsonResponse({"error": "Method not allowed"}, status=405)

#     try:
#         data = json.loads(request.body)
#     except (json.JSONDecodeError, UnicodeDecodeError):
#         return JsonResponse({"error": "Invalid JSON"}, status=400)

#     student = Student.objects.filter(id=student_id).first()

#     if student is None:
#         return JsonResponse({"error": "Student not found"}, status=404)
#     if request.method == "PUT":
#         name = data.get("name")
#         age = data.get("age")
#         course = data.get("course")
#         if name is None or age is None or course is None:
#             return JsonResponse({"error": "All fields are required"}, status=400)
#         student.name = name
#         student.age = age
#         student.course = course

#     elif request.method == "PATCH":
#         if not data:
#             return JsonResponse({"error": "Empty data"}, status=400)
#         if "name" in data:
#             student.name = data["name"]
#         if "age" in data:
#             student.age = data["age"]
#         if "course" in data:
#             student.course = data["course"]
#     else:
#         return JsonResponse({"error": "Method not allowed"}, status=405)

#     student.save()

#     return JsonResponse({
#         "message": "Student updated successfully",
#         "id": student.id,
#         "name": student.name,
#         "age": student.age,
#         "course": student.course
#     })


# @csrf_exempt
# def student_delete(request, student_id):

#     student = Student.objects.filter(id=student_id).first()

#     if student is None:
#         return JsonResponse({"error": "Student not found"}, status=404)

#     if request.method == "DELETE":
#         student.delete()

#         return JsonResponse({
#             "message": "Student deleted successfully"
#         })

#     return JsonResponse({"error": "Method not allowed"}, status=405)