from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    #First, get the standard answer
    response=exception_handler(exc, context)
    if response is not None:
        #Autentication error
        if response.status_code==status.HTTP_401_UNAUTHORIZED:
            custom_response_data={ "message":"Unauthorized"}     
            response.data=custom_response_data
        if response.status_code==status.HTTP_403_FORBIDDEN:
            custom_response_data={ "message":"Forbidden"}     
            response.data=custom_response_data
    return response
   
   