import logging
from django.shortcuts import render
from apps.employee.forms import TransactionUpdateForm
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from apps.employee.services import(
  get_employee_name,
  get_client_transactions,
  paginate_transactions,
  get_transaction_details,
  update_transaction,
  
  )
from django.shortcuts import (
    render, HttpResponse
)
from django.http import JsonResponse, HttpResponse
from django.forms import formset_factory 

from django.forms import modelformset_factory

from .models import (
    Workflow,
    TransactionPath,
    Transaction,
    Employee,
    OrganizationStructure,
    Attachment,
)

from apps.transaction_management.forms import (
    WorkflowForm,
    TransactionForm,
    TransactionStatusForm,
    TransactionPathForm,
    DynamicFieldForm,
    AttachmentForm,
    
)
# TransactionPathFormSet = modelformset_factory(
#     TransactionPath, 
#     form=TransactionPathForm, 
#     extra=1, 
#     can_delete=True
# )


# views.py





# إعداد الـ Logger
logger = logging.getLogger(__name__)


def index(request):
    
    employee_id = 1
    tr_id = 2
    transactions_emp = get_client_transactions(employee_id)
    employee_name = get_employee_name(employee_id)
    page_number = request.GET.get('page')
    page_obj = paginate_transactions(transactions_emp, page_number)

    
    

    # TransactionPathFormSet = formset_factory(TransactionPathForm, extra=1)  # إزالة prefix هنا
    TransactionFormSet = formset_factory(TransactionForm, extra=1)
    WorkflowFormSet = formset_factory(WorkflowForm, extra=1)  # إزالة prefix هنا
    

    workflow_form = WorkflowForm()
    # transaction_form = TransactionForm()
    # attachment_form = AttachmentForm() 
    # transaction_status_form = TransactionStatusForm()
    transaction_path_form = TransactionPathForm()
    # dynamic_field_form = DynamicFieldForm()
    workflows = Workflow.objects.all()
    path = TransactionPath.objects.all()
    transaction_list = Transaction.objects.all()

    employees = Employee.objects.all()
    depts = OrganizationStructure.objects.all()

    attachments = Attachment.objects.all()


    # transaction_path_formset = TransactionPathFormSet(prefix='transaction_path')


    # transaction_path_formset = TransactionPathFormSet(
    #     queryset=TransactionPath.objects.none(),  # عدم جلب أي مسارات موجودة
    #     prefix='transaction_path'
    # )
    return render(request, 'index.html', {
        'workflow_form': workflow_form,
        # 'transaction_form': transaction_form,
        # 'attachment_form': attachment_form,
        # 'transaction_status_form': transaction_status_form,
        'transaction_path_form': transaction_path_form,
        # 'dynamic_field_form': dynamic_field_form,
        'workflows': workflows,
        'path': path,
        # 'transactions': transaction_list,
        # 'transaction_path_formset':transaction_path_formset,
        'transaction_formset': TransactionFormSet(prefix='transaction'),  # استخدام prefix هنا
        # 'workflow_formset': WorkflowFormSet(prefix='workflow'),
        
        # 'clienttransactions':  page_obj,
        # 'page_obj': page_obj,
        'employee_name':employee_name,
        'employees':employees,
        'depts':depts,
        'TransactionPath' : TransactionPath,
        'attachments':attachments,

      

    })







# def client_transactions_list(request):

#     return render(request, 'index.html', {
    
#         'husam': "حسام" 
#     })

