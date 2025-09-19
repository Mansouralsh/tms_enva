from django.urls import path
from . import views




urlpatterns = [
    path('manage_permissions/', views.manage_permissions, name='manage_permissions'),

    path('organization_structure', views.organization_structure_view, name='organization_structure'),
    path('add_structure/', views.add_structure, name='add_structure'),
    

    path('organization/', views.organization_view, name='organization_view'),

   
   path("edit-structure/", views.edit_structure, name="edit_structure"),
   path("delete-structure/", views.delete_structure, name="delete_structure"),
   path("roles/", views.roles_list, name='roles_list'),

   path('operations/', views.operation_list, name='operation_list'),
    path('operations/add/', views.operation_list, name='add_operation'), 
       path('get_structure_employees/', views.get_structure_employees, name='get_structure_employees'),
   

   
    

]   
   

