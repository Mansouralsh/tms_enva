from django.shortcuts import render
from .models import (
    Workflow,
    TransactionPath,
    Transaction,
    DynamicField,
    OrganizationStructure,
    Employee,
    Attachment,
    TransactionStatus,
    ClientTransaction,
    TransactionEvent,
    ClientTransaction,  Employee,
    ArchivedClientTransaction,

    
)
from django.db.models import Prefetch

def transaction_inquiries_view(request):
    return render(request, 'inquiries/transaction_inquiry.html')



def client_inquiries_view(request):
    return render(request, 'inquiries/client_inquiry.html')



def employee_inquiries_view(request):
    return render(request, 'inquiries/employee_inquiry.html')




from django.shortcuts import render
from django.db import connection
def admin_inquiries_view(request):
    statuses = TransactionStatus.objects.all()
    employees = Employee.objects.filter(is_active=True)
    org = OrganizationStructure.objects.filter(parent__isnull=True)
    managements = OrganizationStructure.objects.filter(parent__in=org)
    depts = OrganizationStructure.objects.filter(parent__in=managements)
#   هذا حق الاجراء حق استعلامات الاداريه
    with connection.cursor() as cursor:
        cursor.callproc('GetTransactionTableData')
        results = cursor.fetchall()
        # جلب أسماء الأعمدة بالترتيب
        columns = [col[0] for col in cursor.description]
    
    # تحويل النتائج إلى قائمة قواميس
        transactions = [dict(zip(columns, row)) for row in results]

        # الانتقال إلى النتيجة الثانية: الإحصائيات
        cursor.nextset()
        stats_result = cursor.fetchone()  # جلب صف واحد للإحصائيات

        # ترتيب القيم حسب الاستعلام
        total_transactions = stats_result[0]
        in_progress = stats_result[1]
        completed_or_rejected = stats_result[2]
        overdue = stats_result[3]



#    تابع الاستعلام
    

    return render(request, 'inquiries/admin_inquiry.html', {
        'statuses': statuses,
        'employees': employees,
        'transactions': transactions,
         'managements': managements,
         'depts':depts,
         'total_transactions': total_transactions,
    'in_progress': in_progress,
    'completed_or_rejected': completed_or_rejected,
    'overdue': overdue,
    
    })

    
def document_inquiries_view(request):
    return render(request, 'inquiries/document_inquiry.html')


from django.http import JsonResponse
from django.db import connection
def get_transaction_path(request, transaction_id):
    with connection.cursor() as cursor:
        cursor.callproc('GetTransactionPath', [transaction_id])
        columns = [col[0] for col in cursor.description]
        path = [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]
    return JsonResponse({'success': True, 'path': path})

def get_archived_transactions(request):
    archived = ArchivedClientTransaction.objects.select_related(
        'client', 'transaction', 'archived_by', 'transaction_status'
    ).all()

    data = []
    for item in archived:
        data.append({
            'id': item.id,
            'transaction_name': item.transaction.transaction_name if item.transaction else 'غير معروف',
            'employee_name': item.archived_by.employee_name if item.archived_by else 'غير معروف',
            'status': item.transaction_status.status_name if item.transaction_status else 'غير معروف',
            'created_at': item.created_at.strftime('%Y-%m-%d'),
            'note': item.note or '—',
        })

    return JsonResponse({'success': True, 'archived': data})