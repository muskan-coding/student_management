from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    age = serializers.IntegerField(min_value=16, max_value=100)

    class Meta:
        model = Student
        fields = ("id", "name", "age", "course")
        read_only_fields = ("id",)

    def to_internal_value(self, data):
        if not isinstance(data, dict):
            raise serializers.ValidationError(
                {"non_field_errors": ["Expected a JSON object."]})

        unknown = set(data) - {"name", "age", "course"}
        if unknown:
            raise serializers.ValidationError({
                "non_field_errors": [
                    "Unknown fields: " + ", ".join(sorted(unknown))
                ]
            })

        for field in ("name", "course"):
            if field in data and not isinstance(data[field], str):
                raise serializers.ValidationError(
                    {field: ["Must be text."]}
                )

        if "age" in data and type(data["age"]) is not int:
            raise serializers.ValidationError(
                {"age": ["Must be an integer."]}
            )

        return super().to_internal_value(data)

    def validate(self, attrs):
        if self.partial and not attrs:
            raise serializers.ValidationError(
                "Provide at least one field."
            )
        return attrs



# from rest_framework import serializers

# from .models import Student

# class StudentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Student
#         fields = '__all__'
#         # fields = 'name'
#         # fields = 'name', 'course', 'age'