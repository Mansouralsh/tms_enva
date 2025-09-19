from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Client(models.Model):
    client_id = models.AutoField(primary_key=True)  
    client_name = models.CharField(max_length=100)  
    client_email = models.EmailField(unique=True)  
    client_phone = models.CharField(max_length=15, null=True, blank=True)  
    client_address = models.CharField(max_length=200) 
    client_password = models.CharField(max_length=100) 

    class Meta:
        db_table = 'client'

    def __str__(self):
        return self.client_name




class Organization(models.Model):
    organization_id = models.AutoField(primary_key=True)  
    organization_name = models.CharField(max_length=100, unique=True) 
    organization_address = models.CharField(max_length=100, unique=True) 
    organization_phone = models.CharField(max_length=100, unique=True) 
    organization_email = models.EmailField(unique=True)
    organization_website = models.CharField(max_length=100, unique=True) 
    organization_logo = models.ImageField(upload_to='organization_logos/', null=True, blank=True)
    organization_description = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'Organization'
      
    def __str__(self):
        return self.organization_name
    
    
class TransactionStatus(models.Model):
    transaction_status_id = models.AutoField(primary_key=True)
    status_name = models.CharField(max_length=100, unique=True)
    status_code = models.CharField(max_length=50, default='under_review')

    status_description = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'TransactionStatus'
      
    def __str__(self):
        return self.status_name


class Workflow(models.Model):
    workflow_id = models.AutoField(primary_key=True)
    transaction_status = models.ForeignKey(TransactionStatus, on_delete=models.SET_NULL, null=True)
    workflow_name = models.CharField(max_length=100, unique=True)
    workflow_description = models.CharField(max_length=100)
    created_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True) 

    class Meta:
        db_table = 'Workflow'
      
    def __str__(self):
        return self.workflow_name
    

class TransactionCategory(models.Model):
    name = models.CharField(max_length=50, verbose_name="اسم التصنيف")

    class Meta:
        db_table = 'TransactionCategory'

    def _str_(self):
        return 

class Transaction(models.Model):
    transaction_id = models.AutoField(primary_key=True)
    transaction_name = models.CharField(max_length=100,)
    description = models.TextField(max_length=100,  default='')
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    workflow = models.ForeignKey(Workflow, on_delete=models.SET_NULL, null=True) 

    Category = models.ForeignKey(TransactionCategory, on_delete=models.SET_NULL, null=True) 
 


    class Meta:
        db_table = 'Transaction'
      
    def __str__(self):
        return self.transaction_name




class ClientTransaction(models.Model):
    client_transaction_id = models.AutoField(primary_key=True)
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True)
    transaction = models.ForeignKey(Transaction, on_delete=models.SET_NULL, null=True) 
  #  transaction_status = models.ForeignKey(TransactionStatus, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True) 

    class Meta:
        db_table = 'ClientTransaction'
      
    def __str__(self):
        return str(self.client_transaction_id)



class OrganizationStructure(models.Model):
    organization_structure_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100,)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)  
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, null=True)

    class Meta:
        db_table = 'OrganizationStructure'
      
    def __str__(self):
        return self.name

# class EmployeeType(models.Model):
#     employee_type_id = models.AutoField(primary_key=True)  
#     name = models.CharField(max_length=100)


#     class Meta:
#         db_table = 'EmployeeType'
      
#     def __str__(self):
#         return self.name


class Role(models.Model):
    role_id = models.AutoField(primary_key=True)
    role_name = models.CharField(max_length=50, unique=True, default="موظف")

    class Meta:
        db_table = 'Role'

    def _str_(self):
        return self.role_name
    

class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)  
    employee_name = models.CharField(max_length=100)  
    employee_email = models.EmailField(unique=True)  
    employee_password = models.CharField(max_length=100)  
    date_joined = models.DateField(auto_now_add=True)  
    organization_structure = models.ForeignKey(OrganizationStructure, on_delete=models.SET_NULL, null=True)  
    # employee_type = models.ForeignKey(EmployeeType, on_delete=models.SET_NULL, null=True)  
    role = models.ForeignKey(Role, on_delete=models.CASCADE, null=True, blank=True)  

    is_active = models.BooleanField(default=True)  # حالة الموظف
    force_password_reset = models.BooleanField(default=False)

    class Meta:
        db_table = 'Employee'
      
    def __str__(self):
        return self.employee_name




class TransactionPath(models.Model):
    transaction_path_id = models.AutoField(primary_key=True)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    workflow = models.ForeignKey(Workflow, on_delete=models.SET_NULL, null=True)
    organization_structure = models.ForeignKey(OrganizationStructure, on_delete=models.SET_NULL, null=True)
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True)
    step_name = models.CharField(max_length=100)  
    sequence = models.PositiveIntegerField(null=True,)
    create_date = models.DateTimeField(default=timezone.now) 
    update_date = models.DateTimeField(auto_now=True)

    original_employee = models.ForeignKey(
        'Employee',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='original_paths',
        help_text="الموظف الأصلي قبل التحويل المؤقت"
    )


    class Meta:
        db_table = 'TransactionPath'
      
    def __str__(self):
        return self.step_name



class DynamicField(models.Model):
    FIELD_TYPES = (
        ('text', 'نص'),
        ('number', 'رقم'),
        ('date', 'تاريخ'),
        ('datetime', 'تاريخ ووقت'),
        ('dropdown', 'قائمة منسدلة'),
        ('checkbox', 'خانة اختيار'),
        ('radio', 'زر اختيار'),
        ('email', 'بريد إلكتروني'),
        ('url', 'رابط ويب'),
        ('file', 'ملف'),
        ('textarea', 'نص طويل'),
        ('phone', 'رقم هاتف'),
        ('password', 'كلمة مرور'),
        ('auto_date', 'تاريخ تلقائي'),  
        ('auto_datetime', 'تاريخ ووقت تلقائي'),
    )
    dynamic_field_id = models.AutoField(primary_key=True)
    field_name = models.CharField(max_length=100)
    field_type = models.CharField(max_length=50, choices=FIELD_TYPES, default='text')
    transaction = models.ForeignKey(Transaction, on_delete=models.SET_NULL, null=True)
    required = models.BooleanField(default=False)
    max_length = models.PositiveIntegerField(null=True, blank=True)
    allowed_extensions = models.JSONField(
        null=True, 
        blank=True, 
        default=list,
        verbose_name="الامتدادات المسموحة (للملفات)"
    )
    default_value = models.CharField(max_length=255, null=True, blank=True)
    
    options = models.JSONField(null=True, blank=True, help_text="أدخل الخيارات كقائمة JSON مثل ['خيار1', 'خيار2']")

    class Meta:
        db_table = 'DynamicField'
      



import re 
class FieldValue(models.Model):
    field_value_id = models.AutoField(primary_key=True)
    dynamic_field = models.ForeignKey(DynamicField, on_delete=models.SET_NULL, null=True)
    client_transaction = models.ForeignKey(ClientTransaction, on_delete=models.SET_NULL, null=True)
    value = models.CharField(max_length=100)

    def clean(self):
        super().clean()
        
        
        if not self.dynamic_field:
            raise ValidationError("الحقل الديناميكي غير موجود")
            
        dynamic_field = self.dynamic_field
        
        if dynamic_field.required and not self.value.strip():
            raise ValidationError(f"الحقل {dynamic_field.field_name} مطلوب")
        
        if dynamic_field.field_type == 'number':
            if not self.value.isdigit():
                raise ValidationError(f"الحقل {dynamic_field.field_name} يجب أن يكون رقمًا")
        
        elif dynamic_field.field_type == 'dropdown':
            if self.value not in dynamic_field.options:
                raise ValidationError(f"القيمة {self.value} غير مسموحة للحقل {dynamic_field.field_name}")
        
        elif dynamic_field.field_type == 'email':
            if not re.match(r"[^@]+@[^@]+\.[^@]+", self.value):
                raise ValidationError(f"البريد الإلكتروني غير صالح للحقل {dynamic_field.field_name}")
            
    
        allowed_extensions = ['.pdf', '.docx', '.jpg', '.png']  # امتدادات آمنة
        if any(ext not in allowed_extensions for ext in self.allowed_extensions):
            raise ValidationError("امتدادات الملفات غير مسموحة.")
        
        if self.field_type in ['dropdown', 'radio'] and not self.options:
            raise ValidationError("يجب إدخال خيارات لهذا النوع من الحقول.")
      
        if dynamic_field.field_type in ['auto_date', 'auto_datetime']:
          # توليد القيمة تلقائيًا
          if dynamic_field.field_type == 'auto_date':
              self.value = timezone.now().date().isoformat()
          elif dynamic_field.field_type == 'auto_datetime':
              self.value = timezone.now().isoformat()
        

    def __str__(self):
        return f"{self.dynamic_field.field_name}: {self.value}"
    




class TransactionEvent(models.Model):
    transaction_event_id = models.AutoField(primary_key=True)
    client_transaction = models.ForeignKey(ClientTransaction, on_delete=models.SET_NULL, null=True, blank=True)
    transaction_path = models.ForeignKey(TransactionPath,on_delete=models.SET_NULL, null=True, blank=True)
    status = models.ForeignKey(TransactionStatus,on_delete=models.SET_NULL, null=True, blank=True)
    is_current = models.BooleanField(default=True)
    event_description = models.CharField(max_length=100 , null=True)
    event_date = models.DateTimeField(default=timezone.now)
    

    class Meta:
        db_table = 'TransactionEvent'
      

from django.contrib.auth.models import User




class ArchivedClientTransaction(models.Model):
    original_client_transaction = models.ForeignKey('ClientTransaction', on_delete=models.SET_NULL, null=True)
    client = models.ForeignKey('Client', on_delete=models.SET_NULL, null=True)
    transaction = models.ForeignKey('Transaction', on_delete=models.SET_NULL, null=True)
    transaction_status = models.ForeignKey('TransactionStatus', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField() 
    archived_at = models.DateTimeField(auto_now_add=True)  
    archived_by = models.ForeignKey('Employee', on_delete=models.SET_NULL, null=True)
    note = models.TextField(blank=True, null=True)
    summary = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'ArchivedClientTransaction'  
      
class Attachment(models.Model):
    attachment_id = models.AutoField(primary_key=True)
    file = models.FileField(upload_to='attachments/', null=True, blank=True)  
    file_type = models.CharField(max_length=50, null=True, blank=True) 
    file_size = models.PositiveIntegerField(null=True, blank=True)  
    upload_date = models.DateTimeField(auto_now_add=True) 
    transaction_event = models.ForeignKey(TransactionEvent, on_delete=models.SET_NULL, null=True)
    transaction = models.ForeignKey(Transaction, on_delete=models.SET_NULL, null=True, blank=True , related_name='transaction')
    uploaded_by = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)

    archived_transaction = models.ForeignKey('ArchivedClientTransaction',on_delete=models.SET_NULL, null=True, blank=True, related_name='attachments')


    class Meta:
        db_table = 'Attachment'

    def __str__(self):
        return f"{self.file.name if self.file else 'No File'} uploaded on {self.upload_date.strftime('%Y-%m-%d')}"




class Note(models.Model):
    note_id = models.AutoField(primary_key=True)
    transaction_path = models.ForeignKey(TransactionPath, on_delete=models.SET_NULL, null=True)
    note_content = models.CharField(max_length=100) 
    create_date = models.DateField(auto_now_add=True)

    class Meta:
        db_table = 'Note'
      
    def __str__(self):
        return self.note_content



class Operation(models.Model):
    operation_id = models.AutoField(primary_key=True)
    operation_name = models.CharField(max_length=100)
    parent_operation = models.ForeignKey('Operation', null=True, blank=True,on_delete=models.SET_NULL, related_name='sub_operations')

    class Meta:
        db_table = 'Operation'

    def _str_(self):
        return self.operation_name
    
    

class RolePermission(models.Model):
    role_permission_id = models.AutoField(primary_key=True)
    role = models.ForeignKey(Role, on_delete=models.CASCADE ,default=' ')
    operation = models.ForeignKey(Operation, on_delete=models.CASCADE, default='')
    can_access = models.BooleanField(default=False)

    class Meta:
        unique_together = ('role', 'operation')
        db_table = 'RolePermission'