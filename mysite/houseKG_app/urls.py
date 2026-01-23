from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'reviews/create', CreateReviewViewSet, basename='reviews')

urlpatterns = [
    path('', include(router.urls)),
    path('property/', PropertyListApiView.as_view(), name='property_list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail'),
    path('property/create/', CreatePropertyAPIView.as_view(), name='property_create'),
    path('users/', UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('reviews/', ReviewListAPIView.as_view(), name='review_list'),
    path('reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review_detail'),
    path('regions/', RegionListAPIView.as_view(), name='region_list'),
    path('regions/<int:pk>/', RegionDetailAPIView.as_view(), name='region_detail'),
    path('city/', CityListAPIView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]