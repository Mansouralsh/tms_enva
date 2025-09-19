from django.urls import path , include

from .views import  (
  index,
  

)

urlpatterns = [
  path('', index, name='index'),
  path('transactions/', include('apps.transaction_management.urls')),
  path('employee/', include('apps.employee.urls')),

  path('workflow/', include('apps.transaction_management.urls')),
  path('clinet-transactions/', include('apps.employee.urls')),

  









  
]


