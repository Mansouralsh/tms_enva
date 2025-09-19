import json
import logging

from apps.login_app.decorators import permission_required



from django.views.decorators.http import require_http_methods
from django.db.utils import IntegrityError

from django.contrib import messages
from django.db import transaction
from django.http import JsonResponse, HttpResponse, HttpResponseBadRequest, request
from django.shortcuts import (
    render, redirect, get_object_or_404
)
from django.views.decorators.csrf import csrf_exempt

from .models import (
    Workflow,
    TransactionPath,
    Transaction,
    DynamicField,
    OrganizationStructure,
    Employee,
    Attachment,
)

from .forms import (
    TransactionForm,
    TransactionStatusForm,
    DynamicFieldForm,
    AttachmentForm,
    TransactionPathForm,
    WorkflowForm,
)
from django.forms import modelformset_factory
from django.forms import formset_factory 


TransactionPathFormSet = modelformset_factory(
    TransactionPath, 
    form=TransactionPathForm, 
    extra=1, 
    can_delete=True
)


logger = logging.getLogger(__name__)


transaction_list = Transaction.objects.all()
workflow_form = WorkflowForm()




transaction_list = Transaction.objects.all()
workflows = Workflow.objects.all()


dynamic_field_form = DynamicFieldForm()

transaction_form = TransactionForm()
attachment_form = AttachmentForm() 
transaction_status_form = TransactionStatusForm()

# @permission_required('اداره المعاملات')
def manage_transactions_view(request):
    return render(request, 'transaction/transaction_management.html', {
        'transactions': transaction_list,
        'dynamic_field_form': dynamic_field_form,
        'transaction_form': transaction_form,
        'attachment_form': attachment_form,
        'transaction_status_form': transaction_status_form,

        })





transaction_path_formset = TransactionPathFormSet(prefix='transaction_path')
WorkflowFormSet = formset_factory(WorkflowForm, extra=1)  # إزالة prefix هنا
transaction_path_formset = TransactionPathFormSet(
    queryset=TransactionPath.objects.none(),  # عدم جلب أي مسارات موجودة
    prefix='transaction_path'
)


@permission_required('ادارة سير العمل')
def manage_workflows_view(request):
  
    return render(request, 'workflow/workflow_managment.html', {
        'workflows': workflows,
        'transaction_path_formset':transaction_path_formset,
        'workflow_form': workflow_form,


        })





def workflow_list(request):
    workflows = Workflow.objects.all()
    return HttpResponse("=-=-=-=--=")



def create_workflow(request):
    if request.method == "POST":
        files = request.FILES.getlist('file')
        print(files)
        try:
            workflow_name = request.POST.get("workflow_name", "")
            workflow_description = request.POST.get("workflow_description", "")
            is_active = request.POST.get("is_active", "off") == "on"

            workflow = Workflow.objects.create(
                workflow_name=workflow_name,
                workflow_description=workflow_description,
                is_active=is_active
            )

            total_forms = int(request.POST.get("transaction_path-TOTAL_FORMS", 0))
            transaction_paths = []

            for i in range(total_forms):
                step_name = request.POST.get(f"transaction_path-{i}-step_name", "")
                sequence = request.POST.get(f"transaction_path-{i}-sequence", "0")

                parent_id = request.POST.get(f"transaction_path-{i}-parent")
                parent = get_object_or_404(TransactionPath, transaction_path_id=parent_id) if parent_id else None


                org_structure_id = request.POST.get(f"transaction_path-{i}-organization_structure")
                organization_structure = get_object_or_404(OrganizationStructure, organization_structure_id=org_structure_id)


                employee_id = request.POST.get(f"transaction_path-{i}-employee")
                employee = get_object_or_404(Employee, employee_id=employee_id) if employee_id else None

                try:
                    sequence = int(sequence)
                except ValueError:
                    return HttpResponseBadRequest("قيمة التسلسل غير صالحة")

                transaction_paths.append(
                    TransactionPath(
                        workflow=workflow,
                        step_name=step_name,
                        parent=parent,
                        organization_structure=organization_structure,
                        employee=employee,
                        sequence=sequence
                    )
                )

            TransactionPath.objects.bulk_create(transaction_paths)

            return HttpResponse("تم إنشاء سير العمل بنجاح")

        except Exception as e:
            return HttpResponseBadRequest(f"حدث خطأ: {str(e)}")

    return HttpResponseBadRequest("طريقة الطلب غير مدعومة")





def get_workflow_details(request, workflow_id):
    try:
        
        workflow = Workflow.objects.get(workflow=workflow_id)
        paths = TransactionPath.objects.filter(workflow=workflow)
        
        paths_data = []
        for path in paths:
            paths_data.append({
                "step_name": path.step_name,
                "sequence": path.sequence,
                "parent": path.parent.step_name if path.parent else "",
                "organization": path.organization_structure.name,
                "employee": path.employee.employee_name
            })
        
        return JsonResponse({
            'workflow_name': workflow.workflow_name,
            'description': workflow.workflow_description,
            'is_active': workflow.is_active,
        })
        
    except Workflow.DoesNotExist:
        return JsonResponse({'error': 'Workflow not found'}, status=404)




@require_http_methods(["POST"])
def create_transaction(request):
    try:
        
        form = TransactionForm(request.POST, request.FILES)
        for file in request.FILES.getlist('file'): 
          print(file)
        if not form.is_valid():
            return JsonResponse({
                "status": "error",
                "message": form.errors.as_json()
            }, status=400)

      

        transaction_name = request.POST.get('transaction_name')
        workflow_id = request.POST.get('workflow')
        description = request.POST.get('description', '')

        if not transaction_name or not workflow_id:
            return JsonResponse({
                "status": "error",
                "message": "حقل اسم المعاملة وسير العمل مطلوب"
            }, status=400)

        workflow = get_object_or_404(Workflow, workflow_id=workflow_id)

        transaction  = Transaction.objects.create(
            transaction_name=transaction_name,
            workflow=workflow,
            description=description
        )

        for file in request.FILES.getlist('file'):
            Attachment.objects.create(
                transaction=transaction,
                file=file,
                file_type = file.content_type, 
                file_size = file.size,
                uploaded_by_id = request.user.id if request.user.is_authenticated else None
                )

        field_data = {
          'names': request.POST.getlist('field_name'),
          'types': request.POST.getlist('field_type'),
          'required': request.POST.getlist('required'),
          'max_lengths': request.POST.getlist('max_length'),
          'defaults': request.POST.getlist('default_value'),
          'options': request.POST.getlist('options'),  # جمع الخيارات
          'allowed_extensions': request.POST.getlist('allowed_extensions_input'),  # الامتدادات المسموحة
      }

        field_count = len(field_data['names'])
        if not all(len(v) == field_count for v in field_data.values()):
            return JsonResponse({
                "status": "error",
                "message": "بيانات الحقول غير متسقة"
            }, status=400)

        dynamic_fields = []
        for i in range(field_count):
            try:
                dynamic_fields.append(DynamicField(
                  transaction=transaction,
                  field_name=field_data['names'][i].strip(),
                  field_type=field_data['types'][i].strip(),
                  required=field_data['required'][i].strip().lower() == 'true',
                  max_length=int(field_data['max_lengths'][i]) if field_data['max_lengths'][i].strip() else None,
                  default_value=field_data['defaults'][i].strip() if field_data['defaults'][i] else None,
                  options=','.join([opt.strip() for opt in field_data['options'][i].split(',')]) if field_data['options'][i].strip() else None,
                  allowed_extensions=','.join([ext.strip() for ext in field_data['allowed_extensions'][i].split(',')]) if field_data['allowed_extensions'][i].strip() else None,
                ))
            except Exception as e:
                return JsonResponse({
                    "status": "error",
                    "message": f"خطأ في الحقل رقم {i+1}: {str(e)}"
                }, status=400)

        try:
            DynamicField.objects.bulk_create(dynamic_fields)
        except IntegrityError as e:
            return JsonResponse({
                "status": "error",
                "message": f"خطأ في قاعدة البيانات: {str(e)}"
            }, status=400)

        return JsonResponse({
            "status": "success",
            "message": "تم الإنشاء بنجاح",
            "data": {
                "transaction_id": transaction.transaction_id,
                "fields_count": len(dynamic_fields)
            }
        })

    except Exception as e:
        logger.error(f"Create Transaction Error: {str(e)}")
        return JsonResponse({
            "status": "error",
            "message": "خطأ غير متوقع في الخادم"
        }, status=500)
    



def create_transaction_status(request):
    if request.method == 'POST':
        form = TransactionStatusForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم حفظ حالة المعاملة بنجاح!')
            return redirect('index')
    else:
        form = TransactionStatusForm()
    
    return render(request, 'create_transaction_status.html', {'transaction_status_form': form})







def create_transaction_fields(request):
    if request.method == 'POST':
        form = DynamicFieldForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم حفظ حالة المعاملة بنجاح!')
            return redirect('index')
    else:
        form = DynamicFieldForm()
    
    return render(request, 'create_transaction_fields.html', {'dynamic_field_form': form})




logger = logging.getLogger(__name__)
def get_transaction_details(request, transaction_id):
    print(transaction_id)
    try:
        logger.debug(f"محاولة جلب معاملة برقم {transaction_id}")
        
        transaction = get_object_or_404(
            Transaction.objects
                .select_related('workflow')
                .prefetch_related('dynamicfield_set'),
            transaction_id=transaction_id
        )
        
        response_data = {
            'transaction_id': transaction.transaction_id,
            'transaction_name': transaction.transaction_name,
            'description': transaction.description or 'لا يوجد وصف',
            'status': 'نشطة' if transaction.is_active else 'غير نشطة',
            'workflow_name': transaction.workflow.workflow_name if transaction.workflow else 'غير محدد',
            'workflow_id': transaction.workflow_id,
            'dynamic_fields': [
                {
                    'field_name': df.field_name,
                    'field_type': df.field_type,
                    'dynamic_field_id': df.dynamic_field_id
                } 
                for df in transaction.dynamicfield_set.all()
            ]
        }
        
        logger.info(f"تم إرسال بيانات المعاملة {transaction_id} بنجاح")
        return JsonResponse(
            response_data,
            json_dumps_params={'ensure_ascii': False}
        )

    except Exception as e:
        logger.error(f"خطأ في جلب المعاملة {transaction_id}: {str(e)}", exc_info=True)
        return JsonResponse(
            {'error': 'حدث خطأ داخلي'},
            status=500,
            json_dumps_params={'ensure_ascii': False}
        )
    





import json
from django.shortcuts import render, get_object_or_404
from .models import Transaction, DynamicField, Attachment, Workflow
from .forms import AttachmentForm, DynamicFieldForm

def get_transaction(request, transaction_id):
    # الحصول على المعاملة أو إرجاع 404 إذا لم يتم العثور عليها
    transaction = get_object_or_404(Transaction, transaction_id=transaction_id)
    workflow = transaction.workflow

    # الحصول على المرفقات المرتبطة بالمعاملة
    transaction_attachments = Attachment.objects.filter(transaction_id=transaction_id)

    # الحصول على الحقول الديناميكية المرتبطة بالمعاملة
    dynamic_fields = DynamicField.objects.filter(transaction=transaction)

    # الحصول على جميع سير العمل (workflows) المتاحة
    all_workflows = Workflow.objects.all()

    # تحضير قائمة النماذج (forms) للحقول الديناميكية
    dynamic_field_forms = []
    for field in dynamic_fields:
        # معالجة حقل options
        options = None
        if field.options:
            try:
                # المحاولة الأولى: تحميل كـ JSON
                options = json.loads(field.options)
            except json.JSONDecodeError:
                # المحاولة الثانية: تحويل نص مفصول بفواصل إلى قائمة
                if isinstance(field.options, str):
                    options = [opt.strip() for opt in field.options.split(',') if opt.strip()]
                else:
                    options = None

        # معالجة حقل allowed_extensions
        allowed_extensions = None
        if field.allowed_extensions:
            try:
                allowed_extensions = json.loads(field.allowed_extensions)
            except json.JSONDecodeError:
                if isinstance(field.allowed_extensions, str):
                    allowed_extensions = [ext.strip() for ext in field.allowed_extensions.split(',') if ext.strip()]
                else:
                    allowed_extensions = None

        # تحضير البيانات الأولية للنموذج
        initial_data = {
            'field_name': field.field_name or None,
            'field_type': field.field_type or None,
            'required': field.required if field.required is not None else False,
            'max_length': field.max_length if field.max_length is not None else None,
            'default_value': field.default_value or None,
            'options': options,
            'allowed_extensions': allowed_extensions,
        }

        # إضافة النموذج إلى القائمة
        dynamic_field_forms.append(DynamicFieldForm(initial=initial_data))

    # إعداد البيانات المرسلة إلى القالب
    context = {
        'transaction_data': {
            'transaction_name': transaction.transaction_name,
            'description': transaction.description,
            'workflow': workflow,
            'transaction_id': transaction.transaction_id,
        },
        'dynamic_field_forms': dynamic_field_forms,
        'Workflow_transaction': Transaction.objects.filter(workflow=workflow) if workflow else [],
        'all_workflows': all_workflows,
        'workflow_id': workflow.workflow_id if workflow else None,
        'transaction_attachments': transaction_attachments,
        'attachment_form': AttachmentForm(),
    }

    return render(request, 'transaction/viewTransactionDetails.html', context)


def get_workflow(request, workflow_id):
    workflow = get_object_or_404(Workflow, pk=workflow_id)
    print("workflow_id : " , workflow)
    paths = TransactionPath.objects.filter(workflow=workflow_id)
    

    employees = Employee.objects.all()
    depts = OrganizationStructure.objects.all()
    
    for path in paths:
        path.employee_name = path.employee.employee_name if path.employee else "غير محدد"
        path.name = path.organization_structure.name if path.organization_structure else "غير محدد"
        path.parent_name = path.parent.step_name if path.parent else "لا يوجد"
        # path.transaction_status_name = path.transaction_status.status_name if path.transaction_status else "غير محدد"
    
    context = {
        'workflow_data': {
            'workflow_id': workflow.workflow_id,
            'workflow_name': workflow.workflow_name,
            'workflow_description': workflow.workflow_description,
            'is_active': workflow.is_active,
            'create_date': workflow.created_date,
        },
        'paths': paths,
        'employees': employees,
        'depts': depts,
    }
    
    return render(request, 'workflow/workflow_details.html', context)





def update_workflow(request, workflow_id):
    if request.method == 'POST':
        try:
            data = request.POST

            workflow_name = data.get('workflow_name')
            description = data.get('description')
            is_active = 1 if 'workflow_active' in data else 0

            workflow = get_object_or_404(Workflow, pk=workflow_id)

            workflow.workflow_name = workflow_name
            workflow.workflow_description = description
            workflow.is_active = is_active
            workflow.save()

            print("📥 البيانات المستلمة:", data)

            def safe_int(value):
                try:
                    return int(value)
                except (TypeError, ValueError):
                    return None

            paths_data = {}
            for key, value in data.items():
                if key.startswith('paths['):
                    parts = key.split('][')
                    index = parts[0].split('[')[1]  
                    field_name = parts[1].replace(']', '')  

                    if field_name not in ['transaction_path_id', 'step_name', 'sequence', 'parent_id', 'employee_id', 'dept_id']:
                        continue

                    if index not in paths_data:
                        paths_data[index] = {}
                    paths_data[index][field_name] = value[0] if isinstance(value, list) else value

            for index, path_info in paths_data.items():
                record_id_str = path_info.get('transaction_path_id', '').strip()

                if record_id_str and record_id_str.isdigit():
                    record_id = int(record_id_str)
                    path, created = TransactionPath.objects.get_or_create(
                        transaction_path_id=record_id,
                        defaults={
                            'step_name': path_info.get('step_name', ''),
                            'sequence': safe_int(path_info.get('sequence')),
                            'parent_id': safe_int(path_info.get('parent_id')),
                            'employee_id': safe_int(path_info.get('employee_name')),
                            'organization_structure_id': safe_int(path_info.get('dept_id')),
                            'workflow': workflow,
                        }
                    )
                    if not created:
                        path.step_name = path_info.get('step_name', path.step_name)
                        path.sequence = path_info.get('sequence', path.sequence)
                        path.parent_id = safe_int(path_info.get('parent_id')) if path_info.get('parent_id') else path.parent_id
                        path.employee_id = safe_int(path_info.get('employee_id')) if path_info.get('employee_id') else path.employee_id
                        path.organization_structure_id = safe_int(path_info.get('dept_id')) if path_info.get('dept_id') else path.organization_structure_id

                        path.save()
                        print(f"🔄 تم تحديث المسار {record_id} بنجاح.")
                    else:
                        print(f"✅ تم إنشاء المسار الجديد {record_id} بنجاح.")
                else:
                    new_path = TransactionPath.objects.create(
                        step_name=path_info.get('step_name', ''),
                        sequence=safe_int(path_info.get('sequence')),
                        parent_id=safe_int(path_info.get('parent_id')),
                        employee_id=safe_int(path_info.get('employee_name')),
                        organization_structure_id=safe_int(path_info.get('dept_id')),
                        workflow=workflow,
                    )
                    print(f"✅ تم إنشاء مسار جديد برقم تلقائي {new_path.transaction_path_id} بنجاح.")

            return JsonResponse({
                'status': 'success',
                'message': 'تم تحديث أو إنشاء المسارات بنجاح',
                'paths_data': paths_data
            })

        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': f'حدث خطأ أثناء التحديث: {str(e)}'
            }, status=500)

    return JsonResponse({
        'status': 'error',
        'message': 'طريقة الطلب غير مدعومة'
    }, status=400)





def update_transaction(request, transaction_id):
    if request.method == 'POST':
        
        try:
            form = TransactionForm(request.POST, request.FILES)
            for file in request.FILES.getlist('file'): 
                print("file ", file)
            

            with transaction.atomic(): 
                data = request.POST

                try:
                    transaction_obj = Transaction.objects.get(pk=transaction_id)
                except Transaction.DoesNotExist:
                    return JsonResponse({
                        'status': 'error',
                        'message': 'المعاملة غير موجودة'
                    }, status=404)

                workflow_id = data.get('workflow_id', '').strip() 
                workflow = None
                if workflow_id:  
                    try:
                        workflow = Workflow.objects.get(pk=workflow_id)
                    except Workflow.DoesNotExist:
                        return JsonResponse({
                            'status': 'error',
                            'message': 'سير العمل المحدد غير موجود'
                        }, status=400)

                transaction_obj.transaction_name = data.get('transaction_name', 'بدون اسم')
                transaction_obj.description = data.get('description', '')
                transaction_obj.workflow = workflow 
                transaction_obj.save()

                transaction_instance = Transaction.objects.get(transaction_id=transaction_id)
                for file in request.FILES.getlist('file'):
                  Attachment.objects.create(
                      transaction=transaction_instance,
                      file=file,
                      file_type = file.content_type, 
                      file_size = file.size,
                      uploaded_by_id = request.user.id if request.user.is_authenticated else None
                      )

                existing_fields = {str(f.dynamic_field_id): f for f in transaction_obj.dynamic_fields.all()}
                received_ids = set(data.getlist('field_id[]')) 

                for field_id, field in existing_fields.items():
                    if field_id not in received_ids:
                        field.delete()

                field_names = data.getlist('field_name')
                field_types = data.getlist('field_type')
                required_values = data.getlist('required', [])
                max_lengths = data.getlist('max_length')
                default_values = data.getlist('default_value')
                field_ids = data.getlist('field_id[]')

                for field_id, field_name, field_type, max_length, default_value in zip(
                        field_ids, field_names, field_types, max_lengths, default_values):

                    field_data = {
                        'field_name': field_name,
                        'field_type': field_type,
                        'required': field_id in required_values,  
                        'max_length': max_length,
                        'default_value': default_value
                    }

                    if field_id and field_id in existing_fields:
                        DynamicField.objects.filter(dynamic_field_id=field_id).update(**field_data)
                    else:
                        new_field = DynamicField(**field_data)
                        new_field.transaction = transaction_obj
                        new_field.save()

                return JsonResponse({
                    'status': 'success',
                    'message': 'تم تحديث المعاملة بنجاح'
                })

        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': f'حدث خطأ: {str(e)}'
            }, status=500)

    return JsonResponse({
        'status': 'error',
        'message': 'طريقة الطلب غير مدعومة'
    }, status=400)





def delete_transaction(request):
    if request.method == 'POST':
        try:
            print(request.POST)
            transaction_ids = json.loads(request.POST.get('transaction_ids', '[]').replace("'", '"'))
            transaction_ids = [int(i) for i in transaction_ids]

            print(f"Transaction IDs: {transaction_ids}")

            if transaction_ids:
                transactions = Transaction.objects.filter(transaction_id__in=transaction_ids)
                print(f"Fetched Transactions: {transactions}")
                
                dynamic_fields = DynamicField.objects.filter(transaction_id__in=transaction_ids)
                print(f"Fetched Dynamic Fields: {dynamic_fields}")

                for transaction in transactions:
                    print(f"Transaction ID: {transaction.transaction_id}")
                    print(f"Transaction Name: {transaction.transaction_name}")  

                    related_fields = dynamic_fields.filter(transaction_id=transaction.transaction_id)
                    for field in related_fields:
                        print(f" - Field ID: {field.dynamic_field_id}")
                        print(f" - Field Name: {field.field_name}")  
                        
                        try:
                            associated_transaction = Transaction.objects.get(transaction_id=field.transaction_id)
                            print(f" - Associated Transaction Name: {associated_transaction.transaction_name}")
                        except Transaction.DoesNotExist:
                            print(" - No associated transaction found.")

                transactions.delete() 
                dynamic_fields.delete()  

                print("Transactions and dynamic fields have been deleted.")

                print("Deletion successful. All transactions and their dynamic fields have been removed.")

            else:
                print("No transaction IDs received.")
                return JsonResponse({'status': 'error', 'message': 'No transaction IDs found.'})

            return JsonResponse({'status': 'success'})
        except Exception as e:
            print(f"Error: {e}")
            return JsonResponse({'status': 'error', 'message': str(e)})
    return JsonResponse({'status': 'error', 'message': 'طريقة الطلب غير صحيحة.'})



def delete_workflow(request):
    if request.method == 'POST':
        print(request.POST)
        try:
            print(request.POST)
            workflow_ids = json.loads(request.POST.get('workflow_ids', '[]').replace("'", '"'))
            workflow_ids = [int(i) for i in workflow_ids]

            print(f"workflow IDs: {workflow_ids}")

            if workflow_ids:
                workflows = Workflow.objects.filter(workflow_id__in=workflow_ids)
                print(f"Fetched workflows: {workflows}")  # طباعة الـ workflows بدلاً من workflow

                paths = TransactionPath.objects.filter(workflow_id__in=workflow_ids)
                print(f"Fetched paths : {paths}")

                for workflow in workflows:
                    print(f"workflow ID: {workflow.workflow_id}")
                    print(f"workflow Name: {workflow.workflow_name}")  

                    related_paths = paths.filter(workflow_id=workflow.workflow_id)
                    for path in related_paths:
                        print(f" - path ID: {path.transaction_path_id}")
                        print(f" - path Name: {path.step_name}")  
                        
                        try:
                            associated_workflow = Workflow.objects.get(workflow_id=path.workflow_id)
                            print(f" - Associated Workflow Name: {associated_workflow.workflow_name}")
                        except Workflow.DoesNotExist: 
                            print(" - No associated Workflow found.")

                workflows.delete() 
                paths.delete()  

                print("Workflows and  TransactionPaths have been deleted.")

                print("Deletion successful. All Workflows and their TransactionPaths have been removed.")

            else:
                print("No workflow IDs received.")
                return JsonResponse({'status': 'error', 'message': 'No workflow IDs found.'})

            return JsonResponse({'status': 'success'})
        
        except Exception as e:
            print(f"Error: {e}")
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})
