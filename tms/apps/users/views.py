from django.shortcuts import render, redirect, get_object_or_404
from apps.core.models import Employee, Role, OrganizationStructure
from django.core.paginator import Paginator

from django.db.models import Q
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render
from apps.login_app.decorators import permission_required

def manage_users(request):
    roles = Role.objects.all()
   

    org = OrganizationStructure.objects.filter(parent__isnull=True)
    managements = OrganizationStructure.objects.filter(parent__in=org)
    depts = OrganizationStructure.objects.filter(parent__in=managements)
    
    main_department = request.GET.get('main_department', '').strip()
    sub_department = request.GET.get('sub_department', '').strip()
    department = request.GET.get('department', '').strip()
    search_query = request.GET.get('search', '').strip()
    
    if sub_department:
        depts = OrganizationStructure.objects.filter(parent_id=sub_department)
    else:
        depts = OrganizationStructure.objects.filter(parent__in=managements)

    employees = Employee.objects.all()
    
    if department:
        employees = employees.filter(organization_structure__organization_structure_id=department)
    elif sub_department:
        employees = employees.filter(organization_structure__parent_id=sub_department)
    elif main_department:
        employees = employees.filter(
            Q(organization_structure__organization_structure_id=main_department) | 
            Q(organization_structure__parent_id=main_department) | 
            Q(organization_structure__parent__parent_id=main_department)
        )
    
    if search_query:
        employees = employees.filter(employee_name__icontains=search_query)
    
    paginator = Paginator(employees, 7)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    employee = None
    employee_id = request.GET.get('edit')
    if employee_id:
        employee = get_object_or_404(Employee, employee_id=employee_id)
    
    return render(request, 'users/manage_users.html', {
        'roles': roles,
        'org': org,
        'managemnts': managements,
        'depts': depts,
        'page_obj': page_obj,
        'employee': employee,
        'form_title': 'Edit User' if employee else 'Add User',
        'search_query': search_query,
        'emps': employees,  
    })





def add_user(request):
    roles = Role.objects.all()
    departments_parents = OrganizationStructure.objects.filter(parent__isnull=True)
    employee = None

    # تحميل بيانات المستخدم إذا تم تمرير employee_id
    employee_id = request.GET.get('edit') or request.POST.get('employee_id')
    if employee_id:
        employee = get_object_or_404(Employee, employee_id=employee_id)

    if request.method == 'POST':
        employee_name = request.POST['employee_name']
        employee_email = request.POST['employee_email']
        employee_password = request.POST['employee_password']
        role_id = request.POST['role']
        department_id = request.POST.get('department')
        sub_department_id = request.POST.get('sub_department')
        date_joined = request.POST.get('date_joined')

        # استلام القيم الجديدة
        is_active = request.POST.get('is_active') == 'on'  # تحويل القيمة إلى Boolean
        force_password_reset = request.POST.get('force_password_reset') == 'on'  # تحويل القيمة إلى Boolean



        role = Role.objects.get(role_id=role_id)

        if sub_department_id and sub_department_id.isdigit():
            organization_structure = OrganizationStructure.objects.get(organization_structure_id=int(sub_department_id))
        else:
            organization_structure = OrganizationStructure.objects.get(organization_structure_id=int(department_id)) if department_id else None

        if employee:  # تعديل مستخدم موجود
            employee.employee_name = employee_name
            employee.employee_email = employee_email
            employee.employee_password = employee_password
            employee.role = role
            employee.organization_structure = organization_structure
            employee.date_joined = date_joined

            employee.is_active = is_active
            employee.force_password_reset = force_password_reset

            employee.save()
        else:  # إضافة مستخدم جديد
            Employee.objects.create(
                employee_name=employee_name,
                employee_email=employee_email,
                employee_password=employee_password,
                role=role,
                organization_structure=organization_structure,
                date_joined=date_joined,

                is_active=is_active,
                force_password_reset=force_password_reset
            )

        return redirect('manage_users')

    return render(request, 'users/add_user.html', {
        'roles': roles,
        'departments_parents': departments_parents,
        'employee': employee,  # إرسال بيانات المستخدم للقالب
    })

@permission_required('حذف')
def user_delete(request, employee_id):
    employee = get_object_or_404(Employee, employee_id=employee_id)
    employee.delete()
    return redirect('manage_users')


from django.http import JsonResponse

# def get_sub_departments(request):
#     department_id = request.GET.get('department_id')
#     sub_departments = OrganizationStructure.objects.filter(parent_id=department_id).values('organization_structure_id', 'name')
    
#     return JsonResponse({'sub_departments': list(sub_departments)})
def get_sub_departments(request):
    parent_id = request.GET.get('parent_id')
    sub_departments = list(OrganizationStructure.objects.filter(parent_id=parent_id).values('organization_structure_id', 'name'))
    return JsonResponse({'sub_departments': sub_departments})

def get_departments(request):
    parent_id = request.GET.get('parent_id')
    departments = list(OrganizationStructure.objects.filter(parent_id=parent_id).values('organization_structure_id', 'name'))
    return JsonResponse({'departments': departments})


from django.http import JsonResponse

def get_employees_by_department(request):
    department_id = request.GET.get('department_id')
    employees = Employee.objects.filter(organization_structure_id=department_id)
    
    if not employees.exists():
        sub_departments = OrganizationStructure.objects.filter(parent_id=department_id)
        employees = Employee.objects.filter(organization_structure__in=sub_departments)
    
    employees_data = list(employees.values(
        'employee_id', 'employee_name', 'employee_email', 'role__role_name', 'organization_structure__name'
    ))
    
    return JsonResponse({'employees': employees_data})



from django.contrib import messages
def force_password_reset_view(request):
    """إجبار المستخدم على تغيير كلمة المرور عند تسجيل الدخول الأول"""
    if 'employee_id' not in request.session:
        return redirect('login')  # التأكد من أن المستخدم مسجل الدخول

    employee_id = request.session['employee_id']
    employee = Employee.objects.get(employee_id=employee_id)

    if request.method == 'POST':
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if new_password and new_password == confirm_password:
            employee.employee_password = new_password  # تحديث كلمة المرور
            employee.force_password_reset = False  # تعطيل إجبار التغيير
            employee.save()

            messages.success(request, "✅ تم تغيير كلمة المرور بنجاح!")
            return redirect('home')  # توجيه المستخدم للصفحة الرئيسية
        else:
            messages.error(request, "⚠️ تأكد من تطابق كلمة المرور.")

    return render(request, 'users/force_password_reset.html')

# def user_permissions(request):
#     """
#     إرجاع صفحة تحتوي على الصلاحيات المخزنة في الجلسة.
#     إذا لم توجد صلاحيات، يتم إعادة التوجيه مع رسالة تحذيرية.
#     """
#     permissions = request.session.get('permissions', [])
    
#     if not permissions:
#         messages.warning(request, "ليس لديك صلاحية للوصول إلى هذه الصفحة.")
#         return redirect('index')  # إعادة التوجيه إلى الصفحة الرئيسية

#     # عرض صفحة مع الصلاحيات (استبدل 'permissions.html' باسم القالب الذي تريده)
#     return render(request, 'users/manage_permissions.html', {'permissions': permissions})






