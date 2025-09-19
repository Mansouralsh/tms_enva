# from django.shortcuts import redirect
# from django.contrib import messages

# class PermissionMiddleware:
#     def __init__(self, get_response):
#         self.get_response = get_response

#     def __call__(self, request):
#         allowed_paths = ['login/','index/','base/']  # استثناء بعض المسارات
#         if request.path in allowed_paths:
#             return self.get_response(request)

#         # 🔹 خريطة الترجمة بين أسماء العمليات والأزرار
#         permission_map = {
#             "اضافه مستخدم": "add_user",
#             "تعديل مستخدم": "edit_user",
#             "حذف": "delete_user",
#             "حفظ الصلاحية": "add_permission",
#             "اضافة هيكل": "add_structure",
#             "انشاء معامله جديده": "create_transaction",
#         }

#         # 🔹 خريطة الواجهات مع العمليات المسموحة
#         interface_operations = {
#             'user/manage/': ['اضافه مستخدم', 'تعديل مستخدم', 'حذف'],
#             'organization_structure': ['اضافة هيكل'],
#             'manage_permissions': ['حفظ الصلاحية'],
#             'manage-transactions':['انشاء معامله جديده'], 
#             'manage-workflow':['انشاء معامله جديده'],  
#             # يمكن إضافة باقي الواجهات هنا
#         }

#         # 🔹 جلب الصلاحيات من الجلسة
#         user_permissions = request.session.get('permissions', [])

#         # 🔹 استخراج اسم العملية من بيانات الطلب (POST)
#         operation_name = None
#         for arabic_name, button_name in permission_map.items():
#             if button_name in request.POST:
#                 operation_name = arabic_name
#                 break

#         # 🔹 استخراج عمليات من الروابط
#         if "user/delete" in request.path:
#             operation_name = "حذف"

#         if "add_structure" in request.path:
#             operation_name = "اضافة هيكل"

#         if "add_user" in request.path:
#             operation_name = "اضافه مستخدم"

#         if "add_permission" in request.path:
#             operation_name = "حفظ الصلاحية"

#         if "create_transaction" in request.path:
#             operation_name = "انشاء معامله جديده"



#         # 🔹 التحقق من صلاحية العملية
#         if operation_name and operation_name not in user_permissions:
#             messages.error(request, f"❌ ليس لديك صلاحية لتنفيذ هذه العملية: {operation_name}")
#             return redirect('index')

#         # 🔹 التحقق من صلاحية الواجهة
#         current_interface = None
#         for interface_path, operations in interface_operations.items():
#             if interface_path in request.path:
#                 current_interface = interface_path
#                 break

#         if current_interface:
#             allowed = any(op in user_permissions for op in interface_operations[current_interface])
#             if not allowed:
#                 messages.error(request, "❌ ليس لديك صلاحية للوصول إلى هذه الواجهة.")
#                 return redirect('index')

#         return self.get_response(request)
