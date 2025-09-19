from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'client_portal'

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    #path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.available_transactions, name='available_transactions'),
    # path('submit_client/<int:transaction_id>/', views.submit_client, name='submit_client'),
    path('submit-client/', views.submit_client, name='submit_client'),
    # path('dynamic-form/', views.dynamic_form_view, name='dynamic_form'),
    # path('dynamic-form/<int:transaction_id>/', views.dynamic_form_view, name='dynamic_form'),

    path('request-transaction/<int:transaction_id>/', views.request_transaction, name='request_transaction'),

    path('login/', views.login_view, name='login'),  # هنا تستخدم view الخاصة بك
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),


    path('ssuccee/', views.ssuccee, name='ssuccee'),


]
