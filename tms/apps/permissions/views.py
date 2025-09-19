from django.shortcuts import render, get_object_or_404,redirect
# from .models import Operation, RolePermission
# from users.models import Role
from apps.login_app.decorators import permission_required

from apps.core.models import Role,RolePermission,Operation,OrganizationStructure,Organization,Employee
from .forms import OrganizationStructureForm
@permission_required('ادارة الصلاحية')
def manage_permissions(request):
    roles = Role.objects.all()
    operations = Operation.objects.filter(parent_operation=None).prefetch_related('sub_operations')
    selected_role = None
    role_permissions = []
    employees = []
    

    if request.method == "POST":
        role_id = request.POST.get('role_id')
        selected_role = get_object_or_404(Role, role_id=role_id)
        employees = Employee.objects.filter(role=selected_role)
        permissions = request.POST.getlist('permissions[]')

        # تحديث الصلاحيات
        RolePermission.objects.filter(role=selected_role).update(can_access=False)
        for permission_id in permissions:
            operation = get_object_or_404(Operation, operation_id=permission_id)
            
            RolePermission.objects.update_or_create(
                role=selected_role,
                operation=operation,
                defaults={'can_access': True}
            )
        
    elif request.GET.get('role_id'):
        role_id = request.GET['role_id']
        selected_role = get_object_or_404(Role, role_id=role_id)
        role_permissions = RolePermission.objects.filter(role=selected_role, can_access=True).values_list('operation_id', flat=True)
        employees = Employee.objects.filter(role=selected_role)
        

    return render(request, 'permissions/manage_permissions.html', {
        'roles': roles,
        'operations': operations,
        'selected_role': selected_role,
        'role_permissions': role_permissions,
        'employees': employees,
    })






@permission_required('ادارة الهيكل التنظيمي')
                      
def organization_structure_view(request):

    
    """عرض الهيكل التنظيمي"""
    structures = OrganizationStructure.objects.all()
    organization = Organization.objects.first()
    return render(request, 'permissions/organization_structure.html', {'structures': structures, 'organization': organization})


def add_structure(request):
    organization = Organization.objects.first()  # جلب أول مؤسسة موجودة
    
    if request.method == "POST":
        form = OrganizationStructureForm(request.POST)
        if form.is_valid():
            structure = form.save(commit=False)
            if organization:  
                structure.organization = organization  # تعيين المؤسسة تلقائياً
            structure.save()
            return redirect('organization_structure')
    else:
        form = OrganizationStructureForm()

    structures = OrganizationStructure.objects.all()
    
    return render(request, 'permissions/add_structure.html', {
        'form': form,
        'structures': structures,
        'organization': organization  # إرسال المؤسسة للواجهة إذا احتجت عرضها
    })




# هذا خاصه بجلب الادارات والمستخدمين حسب الادارة المحدد  orgnization.html
def organization_view(request):
    main_departments = OrganizationStructure.objects.filter(parent__isnull=True)  # الإدارات الرئيسية
    selected_department = request.POST.get('department') if request.method == 'POST' else None
    selected_sub_department = request.POST.get('sub_department') if request.method == 'POST' else None

    employees = []
    sub_departments = []

    if selected_department:
        try:
            department = OrganizationStructure.objects.get(organization_structure_id=selected_department)
            sub_departments = OrganizationStructure.objects.filter(parent=department)

            # إعادة ضبط `sub_department` إذا لم يكن تابعًا للإدارة الجديدة
            if selected_sub_department and selected_sub_department not in [str(sub.organization_structure_id) for sub in sub_departments]:
                selected_sub_department = None  

            # جلب المستخدمين بناءً على الاختيارات
            if selected_sub_department:
                employees = Employee.objects.filter(organization_structure__organization_structure_id=selected_sub_department)
            else:
                employees = Employee.objects.filter(organization_structure__in=[department] + list(sub_departments))

        except OrganizationStructure.DoesNotExist:
            selected_department = None  # إعادة ضبط الإدارة عند حدوث خطأ

    return render(request, 'permissions/organization.html', {
        'main_departments': main_departments,
        'sub_departments': sub_departments,
        'employees': employees,
        'selected_department': selected_department,
        'selected_sub_department': selected_sub_department,
    })


from django.http import JsonResponse

def edit_structure(request):
    if request.method == "POST":
        structure_id = request.POST.get("structure_id")
        name = request.POST.get("name")
        structure = get_object_or_404(OrganizationStructure, organization_structure_id=structure_id)
        structure.name = name
        structure.save()
        return JsonResponse({"message": "تم التعديل بنجاح"})

def delete_structure(request):
    if request.method == "POST":
        structure_id = request.POST.get("structure_id")
        structure = get_object_or_404(OrganizationStructure, organization_structure_id=structure_id)
        structure.delete()
        return JsonResponse({"message": "تم الحذف بنجاح"})
    




def roles_list(request):
    roles = Role.objects.all()
    return render(request, 'permissions/roles_list.html', {'roles': roles})






def operation_list(request):
    if request.method == 'POST':
        name = request.POST.get('operation_name')
        parent_id = request.POST.get('parent_operation')
        parent = Operation.objects.get(pk=parent_id) if parent_id else None
        Operation.objects.create(operation_name=name, parent_operation=parent)
        return redirect('operation_list')  # غير الاسم حسب مسار العرض عندك

    operations = Operation.objects.filter(parent_operation__isnull=True)
    return render(request, 'permissions/manage_permissions.html', {'operations': operations})


def get_structure_employees(request):
    structure_id = request.GET.get('structure_id')
    structure = get_object_or_404(OrganizationStructure, pk=structure_id)

    # إحضار جميع الأقسام الفرعية + القسم نفسه
    all_structures = get_sub_structures(structure)
    employees = Employee.objects.filter(organization_structure__in=all_structures, is_active=True)

    return render(request, 'permissions/employee_list.html', {'employees': employees})

def get_sub_structures(root):
    structures = [root]
    children = OrganizationStructure.objects.filter(parent=root)
    for child in children:
        structures += get_sub_structures(child)
    return structures