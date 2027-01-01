from rest_framework import serializers, status
from rest_framework.decorators import(
    api_view, parser_classes, permission_classes
)
from rest_framework.parsers import JSONParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

@api_view(["GET"])
@permission_classes([AllowAny])
def greeting(request):
    name = request.query_params.get("name", "Student").strip()
    return Response({"message" : f"Hello, {name or 'Student'}!"})

@api_view(["POST"])
@parser_classes([JSONParser])
@permission_classes([AllowAny])
def echo(request):
    data = request.data
    if not isinstance(data,dict):
        return Response(
            {"ERROR": "Send a JSON object"},
            status=status.HTTP_400_BAD_REQUEST
        )
    return Response({"Recieved" : data})


class BookingSerializer(serializers.Serializer):
    start_day = serializers.IntegerField(min_value=1)
    end_day = serializers.IntegerField(min_value=1)

    def validate(self, attrs):
        if attrs["end_day"] < attrs["start_day"]:
            raise serializers.ValidationError(
                "END day must not be before start day"
            )
        return attrs

@api_view(["POST"])
@permission_classes([AllowAny])
@parser_classes([JSONParser])
def check_booking(request):
    serializer = BookingSerializer(data=request.data) 
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data
    days = data["end_day"] - data["start_day"] + 1
    return Response({f"Days was for : {days} days"})