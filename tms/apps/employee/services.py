from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.db import connection

from django.shortcuts import get_object_or_404
from django.db import connection
from .models import ClientTransaction
from .forms import TransactionUpdateForm
from django.contrib import messages


def get_employee_name(employee_id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT employee_name FROM Employee WHERE employee_id = %s", [employee_id])
        employee_result = cursor.fetchone()
        return employee_result[0] if employee_result else None

def get_client_transactions(employee_id):
    transactions = []
    
    with connection.cursor() as cursor:
        cursor.callproc('get_transactions', [employee_id])
        while True:
            rows = cursor.fetchall()
            if not rows:
                break
            columns = [col[0] for col in cursor.description]
            transactions.extend([dict(zip(columns, row)) for row in rows])
            
            if cursor.nextset() is None:
                break

    return transactions

def paginate_transactions(transactions, page_number, items_per_page=25):
    paginator = Paginator(transactions, items_per_page)
    
    try:
        page_obj = paginator.page(page_number)
    except (PageNotAnInteger, EmptyPage):
        page_obj = paginator.page(1)
    
    return page_obj





def get_transaction_details(transaction_id, employee_id):
    transaction = get_object_or_404(
        ClientTransaction.objects.select_related('client', 'transaction', 'transaction_status'),
        client_transaction_id=transaction_id
    )

    with connection.cursor() as cursor:
        cursor.callproc('GetTransactionDetails', [transaction_id, employee_id])
        columns = [col[0] for col in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]

    return transaction, results



def update_transaction(transaction, request):
    form = TransactionUpdateForm(request.POST, instance=transaction)
    if form.is_valid():
        form.save()
        messages.success(request, "✅ تم تحديث المعاملة بنجاح!")
        return True
    return False
