from django.urls import path
from . import views


urlpatterns = [
    path('token/', views.CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
	path('token/refresh/', views.CustomTokenRefreshView.as_view(), name='token_refresh'),
    path('authenticate/', views.is_authenticated, name='authenticate'),
    path('logout/', views.logout, name='logout'),
	path('register/', views.register_user, name='register'),
	path('', views.apiOverview, name="api-overview"),
	path('task-list/', views.taskList, name="task-list"),
	path('task-detail/<str:pk>/', views.taskDetail, name="task-detail"),
	path('task-create/', views.taskCreate, name="task-create"),

	path('task-update/<str:pk>/', views.taskUpdate, name="task-update"),
	path('task-delete/<str:pk>/', views.taskDelete, name="task-delete"),
]