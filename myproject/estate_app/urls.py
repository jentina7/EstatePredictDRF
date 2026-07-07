from django.urls import path, include
from .views import *
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r"review", ReviewViewSets, basename="review-list"),


urlpatterns = [
    path("", include(router.urls)),
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

    path('property/', PropertyListAPIView.as_view(), name= "property_list"),
    path('property/<int:pk>', PropertyRetrieveUpdateDestroyAPIView.as_view(), name='property_detail'),
    path('users/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>', UserProfileRetrieveUpdateDestroyAPIView.as_view(), name='user_detail'),
    path('predict/', PredictPrice.as_view(), name='predict_price')
]