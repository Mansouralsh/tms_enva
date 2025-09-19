from django.shortcuts import render ,redirect,get_object_or_404
from django.http import JsonResponse

from django.shortcuts import redirect
from django.contrib import messages
from apps.core.models import Employee

from apps.core.models  import  RolePermission

def login_view(request):
    """تسجيل الدخول والتحقق من الصلاحيات بدون check_password"""
    if request.method == 'POST':
        employee_name = request.POST.get('username')
        employee_password = request.POST.get('password')

        try:
            employee = Employee.objects.get(employee_name=employee_name)


            if not employee.is_active:
                return render(request, 'login.html', {'error': '🚫 هذا الحساب موقوف، يرجى التواصل مع الإدارة'})


            
            if employee_password == employee.employee_password: 
                request.session['employee_id'] = employee.employee_id
                request.session['employee_name'] = employee.employee_name
                request.session['employee_email'] = employee.employee_email
                request.session['role'] = employee.role.role_name


            
                
                

                if employee.force_password_reset:
                    return redirect('force_password_reset')  

                role_permissions = RolePermission.objects.filter(role=employee.role, can_access=True).select_related('operation')
                permissions = [perm.operation.operation_name for perm in role_permissions]
                request.session['permissions'] = permissions

                print(f"✅ الصلاحيات المخزنة في الجلسة: {permissions}")  

                return redirect('index') 
            else:
                return render(request, 'login.html', {'error': 'كلمة المرور غير صحيحة'})
        except Employee.DoesNotExist:
           return render(request, 'login.html', {'error': 'المستخدم غير موجود'})

    return render(request, 'login.html')




def logout_view(request):
    
    request.session.flush()
    messages.success(request, "تم تسجيل الخروج بنجاح.") 
    return redirect('login') 
   



from django.http import JsonResponse
from django.contrib import messages

def user_permissions(request):
    permissions = request.session.get('permissions', [])
    if not permissions:
        messages.warning(request, "ليس لديك صلاحية للوصول إلى هذه الصفحة.")
        return redirect('index')  
    """إرجاع قائمة الصلاحيات المخزنة في الجلسة"""
    return JsonResponse({"permissions": permissions}, json_dumps_params={'ensure_ascii': False})

