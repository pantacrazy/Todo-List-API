from django.urls import path,include
from .views import task_list,task_detail,user_registration
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
urlpatterns = [
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    path('api/',task_list.as_view(),name='todo-list'),
    path('api/<int:pk>/',task_detail.as_view(),name='task_detail'),
    path('api-token-auth/', TokenObtainPairView.as_view(), name='api_token_auth'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api-token-registration/',user_registration.as_view(),name='api-registration'),
]

