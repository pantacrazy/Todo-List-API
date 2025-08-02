from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from django.contrib.auth.models import User
from todo.models import task
from rest_framework_simplejwt.tokens import RefreshToken,AccessToken
from datetime import timedelta
from django.utils import timezone
user='testuser'
password='testpassword'
class AuthenticationTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username=user, password=password)
        self.client = APIClient()
    
    def test_user_login(self):
      
        url = reverse('api_token_auth') 
        data = {
            'username': user,
            'password': password
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
       
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
    
    def test_create_user(self):
        url = reverse('api-registration')
        data = {
            'username': 'usertest',
            'email': 'testuser@test.com',
            'password': 'testpassword',
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        self.assertIn('tokens', response.data)
        self.assertIn('access', response.data['tokens'])
        self.assertIn('refresh', response.data['tokens'])
    
    def test_login_with_invalid_credentials(self):
       
        url = reverse('api_token_auth')
        data = {
            'username': 'invaliduser',
            'password': 'invalidpassword'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    
    def test_token_refresh(self):
        
        login_url = reverse('api_token_auth')
        login_data = {'username': user, 'password': password}
        login_response = self.client.post(login_url, login_data, format='json')
        refresh_token = login_response.data['refresh']
        
       
        refresh_url = reverse('token_refresh')
        refresh_data = {'refresh': refresh_token}
        response = self.client.post(refresh_url, refresh_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
class TodoTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username=user, password=password)
        
        
        
        self.client = APIClient() 
       
        self.access_token = str(AccessToken.for_user(self.user))
        
       
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.access_token)
        
        self.data_total = [
            {'title': 'test list1', 'description': 'A simple description'},
            {'title': 'test list2', 'description': 'A simple description2'}
        ]
    def test_access_with_expired_token(self):
  
        expired_token = RefreshToken.for_user(self.user)
        expired_access_token = AccessToken.for_user(self.user)
        expired_access_token.set_exp(
        from_time=timezone.now() - timedelta(minutes=15),
        lifetime=timedelta(minutes=10)
    )  
        
        
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + str(expired_access_token))
        url = reverse('todo-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(response.data['message'], "Unauthorized")

    def test_list_todo(self):
        url=reverse('todo-list')
        for data in self.data_total:
            task.objects.create(title=data['title'],description=data['description'],user=self.user)
        response=self.client.get(url)
        self.assertEqual(response.status_code,status.HTTP_200_OK)
       
        response_titles= [item['title'] for item in response.data['data']]
        for todo in self.data_total:
            self.assertIn(todo['title'],response_titles)
        
        for item in response.data['data']:
            self.assertIn('title', item)
            self.assertIn('description', item)
        
    def test_list_todos_unauthenticated(self):
        self.client.credentials()  
        url = reverse('todo-list')
        response = self.client.get(url)
        self.assertIn('message',response.data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_new_todo(self):
        url=reverse('todo-list')
        data={
            'title':'newTitle',
            'description':'NewDescription'
        }
        response=self.client.post(url,data,format='json')
        self.assertIn('title',response.data)
        self.assertIn('description',response.data)
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'],'newTitle')
        self.assertEqual(response.data['description'],'NewDescription')

    def test_update_todo(self):
        url=reverse('task_detail',args=[1])
        for data in self.data_total:
            task.objects.create(title=data['title'],description=data['description'],user=self.user)
        data={'title':'updatedTitle','description':'updatedDescription'}
        response=self.client.put(url,data,format='json')
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertIn('title',response.data)
        self.assertIn('description',response.data)
        self.assertEqual(response.data['title'],'updatedTitle')
        self.assertEqual(response.data['description'],'updatedDescription')

    def test_delete_todo(self):
        url=reverse('task_detail',args=[1])
        for data in self.data_total:
            task.objects.create(title=data['title'],description=data['description'],user=self.user)
        response=self.client.delete(url)
        self.assertEqual(response.status_code,status.HTTP_204_NO_CONTENT)

    def test_fail_delete_todo(self):
        url=reverse('task_detail',args=[3])
        for data in self.data_total:
            task.objects.create(title=data['title'],description=data['description'],user=self.user)
        response=self.client.delete(url)
        self.assertEqual(response.status_code,status.HTTP_404_NOT_FOUND)
    
    def test_fail_update_todo(self):
        url=reverse('task_detail',args=[3])
        for data in self.data_total:
            task.objects.create(title=data['title'],description=data['description'],user=self.user)
        data={'title':'updatedTitle','description':'updatedDescription'}
        response=self.client.put(url,data,format='json')
        self.assertEqual(response.status_code,status.HTTP_404_NOT_FOUND)


            
