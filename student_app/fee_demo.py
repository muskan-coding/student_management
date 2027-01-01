from rest_framework import serializers
from rest_framework.decorators import(
    api_view, parser_classes, permission_classes
)
from rest_framework.parsers import JSONParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

class FeeSerializer(serializers.Serializer):
    monthly_fee = serializers.IntegerField(min_value = 1)
    months = serializers.IntegerField(min_value = 1)
    scholarship = serializers.IntegerField(min_value=0, max_value=100)

@api_view(["POST"])
@permission_classes([AllowAny])
@parser_classes([JSONParser])
def calculate_fee(request):
    serializer = FeeSerializer(data = request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data
    total = data["monthly_fee"] * data["months"]
    discount = total * data["scholarship"] / 100
    return Response({
        "total_fee" : total,
        "discount" : discount,
        "final_fee" : total - discount
    })
    
