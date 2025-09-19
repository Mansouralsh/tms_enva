from django.urls import path
from .views import  (
  create_workflow,
  create_transaction,
  create_transaction_status,
  create_transaction_fields ,
  get_transaction_details,
  get_transaction,
  get_workflow,
  update_workflow,
get_workflow_details,
workflow_list,
update_transaction,
delete_transaction,
delete_workflow,
manage_transactions_view,
manage_workflows_view,

)

from django.conf.urls.static import static

urlpatterns = [
    path('manage-transactions/', manage_transactions_view, name='manage_transactions'),

    path('manage-transactions/', manage_transactions_view, name='transaction_management'),
    path('manage-workflow/', manage_workflows_view, name='workflow_management'),


    path('create-workflow/', create_workflow, name='create-workflow'),
    path('create-transaction/', create_transaction, name='create_transaction'),
    path('create-transaction-status/', create_transaction_status, name='create_transaction_status'),
    path('create-transaction-fields/', create_transaction_fields, name='create_transaction_fields'),
    path('workflows/', workflow_list, name='workflow_list'),

     path('delete_transaction/', delete_transaction, name='delete_transaction'),
     path('delete_workflow/', delete_workflow, name='delete_workflow'),



    path('get-workflow/<int:workflow_id>/', get_workflow, name='get-workflow'),

    path('update-workflow/<int:workflow_id>/', update_workflow, name='update_workflow'),
    path('update-transaction/<int:transaction_id>/', update_transaction, name='update_transaction'),






    path('get-transaction-details/<int:transaction_id>/', get_transaction_details, name='get_transaction_details'),
    path('get-transaction/<int:transaction_id>/', get_transaction, name='get_transaction'),

     path('get-workflow-details/<int:workflow_id>', get_workflow_details, name='workflow-details'),
    

]

