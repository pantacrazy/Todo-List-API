from django.shortcuts import render
from rest_framework.authentication import BasicAuthentication, SessionAuthentication,TokenAuthentication
from rest_framework import generics,viewsets,permissions,status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import task
from .serializers import task_serializer,user_serializer
from .pagination import LargeResultsSetPagination
from .permissions import IsOwnerOrReadOnly
from django.contrib.auth.models import User
from .filterset import todo_filters
from django_filters.rest_framework import DjangoFilterBackend,OrderingFilter
from rest_framework.decorators import action
from rest_framework_simplejwt.authentication import JWTAuthentication
# Create your views here.
class task_list(generics.ListAPIView):
    queryset=task.objects.all()
    serializer_class=task_serializer
    permission_classes=[permissions.IsAuthenticated]
    authentication_classes=[BasicAuthentication,SessionAuthentication,JWTAuthentication]
    pagination_class=LargeResultsSetPagination
    filterset_class=todo_filters
    filter_backends = [DjangoFilterBackend]
    def post(self,request,format=None):
        user=request.user
        serializer=task_serializer(data=request.data,user_id=user.id)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class user_view_set(viewsets.ModelViewSet):
    queryset=User.objects.all().order_by('-date_joined')
    serializer_class=user_serializer
    permission_classes=[permissions.IsAuthenticated,IsOwnerOrReadOnly]

class task_detail(generics.RetrieveUpdateDestroyAPIView):
    queryset=task.objects.all()
    serializer_class=task_serializer
    lookup_field='pk'
    permission_classes=[permissions.IsAuthenticated,IsOwnerOrReadOnly]
    authentication_classes=[BasicAuthentication,SessionAuthentication,TokenAuthentication,JWTAuthentication]

class user_registration(generics.CreateAPIView):
    serializer_class=user_serializer
    def post(self,request,*args,**kwargs):
        serializer=self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=serializer.save()
        tokens = serializer.get_token(user)
        
        return Response({
            'user': {
                'username': user.username,
                'email': user.email
            },
            'tokens': tokens,
            'message': 'User registered successfully'
        }, status=status.HTTP_201_CREATED)