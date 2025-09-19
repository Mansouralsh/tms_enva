
from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
     path('permissions/', views.user_permissions, name='user_permissions'),
    
    


    
]




