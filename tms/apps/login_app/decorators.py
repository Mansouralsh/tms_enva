

from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps
from apps.core.models  import  Operation

def permission_required(required_permission):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            user_permissions = request.session.get('permissions', [])

            try:
                # 🔍 جلب العملية المطلوبة من قاعدة البيانات
                parent_operation = Operation.objects.get(operation_name=required_permission)

                # 🔍 جلب كل العمليات الفرعية (الأبناء)
                child_operations = parent_operation.sub_operations.all()

                # 🔍 بناء قائمة بأسماء العمليات المطلوبة (الأب + الأبناء)
                all_allowed_operations = [parent_operation.operation_name] + [child.operation_name for child in child_operations]

                # ✅ التحقق: هل للمستخدم أي صلاحية من هذه العمليات؟
                if not any(op in user_permissions for op in all_allowed_operations):
                    messages.error(request, f"❌ ليس لديك صلاحية للوصول إلى: {required_permission} أو أي من العمليات الفرعية.")
                    return redirect('index')

            except Operation.DoesNotExist:
                messages.error(request, "❌ العملية غير موجودة.")
                return redirect('index')

            return view_func(request, *args, **kwargs)

        return _wrapped_view
    return decorator
