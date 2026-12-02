from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import Response
from . serializer import ProfileSerializer


class LoginApiView(APIView):

    def post(self,request,*args,**kwargs):

        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username,password=password)

        if user:
            refresh_token = RefreshToken.for_user(user)
            access_token = refresh_token.access_token

            data = {'refresh token':str(refresh_token), 'access token':str(access_token)}

            return Response(data,status=200)

        data = {'msg: invalid user'}

        return Response(data,status=200)

class RegsiterApiView(APIView):


    def post(self,request,*args,**kwargs):
        serializer = ProfileSerializer

        if serializer.is_valid():
            profile = serializer.save()

            profile.role = 'user'
            profile.set_password(serializer.validated_data.get('password'))
            profile.save()
