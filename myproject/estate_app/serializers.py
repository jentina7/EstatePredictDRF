from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ("username", "email", "password")
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            "user": {
                "username": instance.username,
                "email": instance.email,
            },
            'access': str(refresh.access_token),
            "refresh": str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only= True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, data):
        self.token = data['refresh']
        return data

    def save(self, **kwargs):
        try:
            token = RefreshToken(self.token)
            token.blacklist()
        except Exception as e:
            raise serializers.ValidationError({'detail': 'Недействительный или уже отозванный токен'})



class UserProfileListSerializer(ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'first_name', 'last_name', 'email']


class UserProfileDetailSerializer(ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class RegionSerializer(ModelSerializer):
    class Meta:
        model = Region
        fields = ['region_name']


class CitySerializer(ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class ImagesSerializer(ModelSerializer):
    class Meta:
        model = Images
        fields = ['images']


class PropertyListSerializer(serializers.ModelSerializer):
    region = RegionSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    first_image = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = ["id", "title", "price", "property_type", "region", "city", "area", "rooms", "first_image",]

    def get_first_image(self, obj):
        image = obj.images.first()
        return image.images.url if image else None


class UserProfileForPropertySerializer(ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email']


class PropertyDetailSerializer(serializers.ModelSerializer):
    region = RegionSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    seller = UserProfileForPropertySerializer(read_only=True)
    images = ImagesSerializer(read_only=True, many=True)
    created_at = serializers.DateTimeField(format="%d-%m-%Y %H:%M")

    class Meta:
        model = Property
        fields = ["id", "title", "description", "property_type", "region", "city", "address",
            "district", "price", "area", "rooms", "floor", "total_floors", "condition", "documents", "seller", "images", "created_at"]


class ReviewSerializer(ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class PredictPriceSerializer(serializers.ModelSerializer):
    # GrLivArea = serializers.IntegerField()
    # YearBuilt = serializers.IntegerField()
    # GarageCars = serializers.IntegerField()
    # TotalBsmtSF = serializers.IntegerField()
    # FullBath = serializers.IntegerField()
    # OverallQual = serializers.IntegerField()
    # Neighborhood = serializers.CharField(max_length=50)
    class Meta:
        model = House
        fields = '__all__'