from django.urls import path
from .views import(
  transaction_detail ,
  get_client_transaction,
  incoming_transactions_list,
  outgoing_transactions_list, 
  )


urlpatterns = [
    path('get-client-transactions/', get_client_transaction, name='get_client_transaction'),
    path('transaction-detail/<int:client_transaction_id>/',transaction_detail, name='transaction_detail'),
    path('incoming-transactions/', incoming_transactions_list, name='incoming_transactions'),
    path('outgoing-transactions/', outgoing_transactions_list, name='outgoing_transactions'),

] 
