from django.urls import path
from .views import (
    client_inquiries_view,
    transaction_inquiries_view,
    employee_inquiries_view,
    admin_inquiries_view,
    document_inquiries_view,
    get_transaction_path,
    get_archived_transactions,
   
    # transaction_list,
    
)

urlpatterns = [
    path('transaction-inquiries/', transaction_inquiries_view, name='Transaction_inquiries'),
    path('client-inquiries/', client_inquiries_view, name='client_inquiries'),
    path('employee-inquiries/', employee_inquiries_view, name='employee_inquiries'),
    path('admin-inquiries/', admin_inquiries_view, name='admin_inquiries'),
    path('document-inquiries/', document_inquiries_view, name='document_inquiries'),
    path('get-transaction-path/<int:transaction_id>/', get_transaction_path, name='get_transaction_path'),
    path('get-archived-transactions/', get_archived_transactions, name='get_archived_transactions'),


    
    

       
    
]