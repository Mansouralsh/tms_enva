

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('user_list/', views.manage_users, name='user_list'),
#     path('<int:user_id>/', views.manage_users, name='edit_user'),
#     path('delete/<int:user_id>/', views.delete_user, name='delete_user'),
# ]



from django.urls import path 
from . import views
from .views import manage_users, user_delete ,get_sub_departments,get_employees_by_department,add_user,force_password_reset_view


urlpatterns = [

    path('user/manage/', manage_users, name='manage_users'),
    path('user/delete/<int:employee_id>/', user_delete, name='user_delete'),

    path('add_user/', add_user, name='add_user'),

    path('get-sub-departments/', get_sub_departments, name='get_sub_departments'),

    path('get_employees_by_department/', get_employees_by_department, name='get_employees_by_department'),

    path('force-password-reset/', force_password_reset_view, name='force_password_reset'),
    # urls.py
    path('get_departments/', views.get_departments, name='get_departments'),
    
    
#  path('permissions/', views.user_permissions, name='user_permissions'),


]