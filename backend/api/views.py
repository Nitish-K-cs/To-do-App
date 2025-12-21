from django.shortcuts import render
from django.http import JsonResponse

from rest_framework.decorators import api_view , permission_classes
from rest_framework.permissions import IsAuthenticated , AllowAny
from rest_framework.response import Response
from .serializers import TaskSerializer , userRegisterSerializer

from django.contrib.auth.models import User

from rest_framework_simplejwt.views import (
	TokenObtainPairView,
	TokenRefreshView,
)

from .models import Task
# Create your views here.


class CustomTokenObtainPairView(TokenObtainPairView):
	def post(self, request, *args, **kwargs):
		try:
			response = super().post(request, *args, **kwargs)
			tokens = response.data 

			access_token = tokens.get('access')
			refresh_token = tokens.get('refresh')

			res = Response()

			res.data = {'success': True}

			res.set_cookie(key = 'access_token', value = access_token, httponly=True , secure = True , samesite='None' , path='/')

			res.set_cookie(key = 'refresh_token', value = refresh_token, httponly=True , secure = True , samesite='None' , path='/')

			return res
				
		except:
			return Response({'success': False})
	
class CustomTokenRefreshView(TokenRefreshView):
	def post(self, request, *args, **kwargs):
		try:
			refresh_token = request.COOKIES.get('refresh_token')

			request.data['refresh'] = refresh_token

			response = super().post(request, *args, **kwargs)

			tokens = response.data 

			access_token = tokens.get('access')

			res = Response()

			res.data = {'refreshed': True}

			res.set_cookie(key = 'access_token', value = access_token, httponly=True , secure = True , samesite='None' , path='/')

			return res
				
		except:
			return Response({'refreshed': False})



@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
	serializer = userRegisterSerializer(data=request.data)
	if serializer.is_valid():
		serializer.save()
		return Response(serializer.data)	
	return Response(serializer.errors)


@api_view(['POST'])
def logout(request):
	try:
		res = Response()
		res.delete_cookie('access_token', path='/')
		res.delete_cookie('refresh_token', path='/')
		res.data = {'logout': True}
		return res
	except:
		return Response({'logout': False})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def is_authenticated(request):
	return Response({'is_authenticated': True})


@api_view(['GET'])
def apiOverview(request):
	api_urls = {
		'List':'/task-list/',
		'Detail View':'/task-detail/<str:pk>/',
		'Create':'/task-create/',
		'Update':'/task-update/<str:pk>/',
		'Delete':'/task-delete/<str:pk>/',
		}

	return Response(api_urls)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def taskList(request):
	tasks = Task.objects.filter(user=request.user).order_by('-id')
	serializer = TaskSerializer(tasks, many=True)
	return Response(serializer.data)

@api_view(['GET'])
def taskDetail(request, pk):
	tasks = Task.objects.get(id=pk)
	serializer = TaskSerializer(tasks, many=False)
	return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def taskCreate(request):
	serializer = TaskSerializer(data=request.data)

	if serializer.is_valid():
		serializer.save(user=request.user)

	return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def taskUpdate(request, pk):
	task = Task.objects.get(id=pk , user=request.user)
	serializer = TaskSerializer(instance=task, data=request.data)

	if serializer.is_valid():
		serializer.save()

	return Response(serializer.data)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def taskDelete(request, pk):
	task = Task.objects.get(id=pk , user=request.user)
	task.delete()

	return Response('Item succsesfully delete!')