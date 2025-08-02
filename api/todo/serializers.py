from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.validators import UniqueValidator
from .models import task
from rest_framework.fields import empty
from rest_framework_simplejwt.tokens import RefreshToken
class task_serializer(serializers.ModelSerializer):
    class Meta:
        model=task
        fields=('title','description')
    def __init__(self, instance=None, data=empty, **kwargs):
        #self.user_id=kwargs.get('user_id')
        self.user_id=kwargs.pop('user_id',None)
        super().__init__(instance, data, **kwargs)
            
    def create(self, validated_data):
        try:
            user=User.objects.get(id=self.user_id)
            new_task=task.objects.create(title=validated_data['title'],description=validated_data['description'],user=user)
        except TypeError as error:
            raise error
        return new_task
class user_serializer(serializers.HyperlinkedModelSerializer):
    email = serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all())]
    )
    password = serializers.CharField(write_only=True, required=True)
    class Meta:
        model=User
        fields=('id','username','email','password')
        extra_kwargs = {
            'password': {'write_only': True},
        }
    def create(self, validated_data):
        user=User.objects.create_user(username=validated_data['username'],email=validated_data['email'],
                                 password=validated_data['password'])
        return user
    def get_token(self,obj):
        refresh=RefreshToken.for_user(obj)
        return { 'refresh': str(refresh),
                'access':str(refresh.access_token)}
        #token,created=Token.objects.get_or_create(user=obj)
        #return token.key