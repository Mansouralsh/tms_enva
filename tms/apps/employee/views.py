# استيرادات من Django
from django.shortcuts import render ,redirect
from .forms import TransactionUpdateForm

from .services import get_transaction_details, update_transaction  
from .forms import AttachmentForm

from .services import (
    get_employee_name,
    get_client_transactions,
    paginate_transactions,
    get_transaction_details,
)

def incoming_transactions_list(request):
    # employee_id = 6
    employee_id = request.session.get('employee_id')
    if not employee_id:
        return redirect('login')
    tr_id = 2
    transactions_emp = get_client_transactions(employee_id)
    employee_name = get_employee_name(employee_id)
    page_number = request.GET.get('page')
    page_obj = paginate_transactions(transactions_emp, page_number)

    return render(request, 'incoming_transactions.html', {
        'clienttransactions':  page_obj,
        'page_obj': page_obj,
        })


def get_client_transaction(request):
  pass


def transaction_detail(request,client_transaction_id):
    attachment_form = AttachmentForm() 
    
    print("تم تنفيذ الدالة !")
    emp_id = 6

    transaction, transaction_paths = get_transaction_details(client_transaction_id, emp_id)
    form = TransactionUpdateForm(instance=transaction)

    return render(request, 'transaction_detail.html', {
      'transaction': transaction,
      'form': form,
      'transaction_paths': transaction_paths,
      'attachment_form' : attachment_form,
      
  })



def outgoing_transactions_list(request):
    return render(request, 'outgoing_transactions.html')
