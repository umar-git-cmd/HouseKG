from rest_framework import serializers

from .models import *






from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserProfileRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'password', 'first_name', 'last_name')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()






class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role']

class CityNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name',]

class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username',]


class PropertyListSerializer(serializers.ModelSerializer):
    city = CityNameSerializer(read_only=True)
    class Meta:
        model = Property
        fields = ['id', 'title', 'images', 'price', 'city']

class CityListSerializer(serializers.ModelSerializer):
    property = PropertyListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['city_name', 'property']

class CityDetailSerializer(serializers.ModelSerializer):
    property = PropertyListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['city_name', 'property']







class RegionListSerializer(serializers.ModelSerializer):
    property = PropertyListSerializer(many=True, read_only=True)
    class Meta:
        model = Region
        fields = ['region_name','property']

class RegionDetailSerializer(serializers.ModelSerializer):
    property = PropertyListSerializer(many=True, read_only=True)
    class Meta:
        model = Region
        fields = ['region_name','property']


class RegionNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['region_name',]

class DistrictSerializer(serializers.ModelSerializer):
    class Meta:
        model = District
        fields = ['district_name',]



class ReviewListSerializer(serializers.ModelSerializer):
    date_publication = serializers.DateTimeField(format='%m/%d/%Y %I:%M %p')
    class Meta:
        model = Review
        fields = '__all__'

class ReviewDetailSerializer(serializers.ModelSerializer):
    date_publication = serializers.DateTimeField(format='%m/%d/%Y %I:%M %p')

    class Meta:
        model = Review
        fields = '__all__'

class CreateReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class PropertyDetailSerializer(serializers.ModelSerializer):
    region = RegionNameSerializer(read_only=True)
    city = CityNameSerializer(read_only=True)
    district = DistrictSerializer(read_only=True)
    seller = UserProfileNameSerializer(read_only=True)
    reviews = ReviewListSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = ['title', 'images', 'description', 'price', 'region', 'city', 'district', 'seller', 'reviews']

class CreatePropertySerializer(serializers.ModelSerializer):
    region = RegionNameSerializer(read_only=True)
    city = CityNameSerializer(read_only=True)
    district = DistrictSerializer(read_only=True)
    seller = UserProfileNameSerializer(read_only=True)
    reviews = ReviewListSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = ['title', 'images', 'description', 'price', 'region', 'city', 'district', 'seller', 'reviews']