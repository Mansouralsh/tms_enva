from django import forms
from .models import(
  Transaction,
  TransactionStatus,
  TransactionPath,
  Workflow,
  OrganizationStructure,
  Employee,
  DynamicField,
  Attachment,
  
)

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['transaction_name', 'workflow', 'description']
        
        labels = {
            'transaction_name': 'اسم المعاملة',
            'workflow': 'سير العمل',
            'description': 'الوصف',
        }
        
        widgets = {
            'transaction_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسم المعاملة',
                'style': 'text-align:right;',  
                'autocomplete': 'off',
            }),
            
            'workflow': forms.Select(attrs={
                'class': 'form-select',  
                'style': 'text-align:right;',
            }),
            
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل وصف المعاملة',
                'style': 'text-align:right;',
                'rows': 3,
                'cols': 40,
                'autocomplete': 'off',
            }),
        }




class AttachmentForm(forms.ModelForm):
    class Meta:
        model = Attachment
        fields = ['file']
        
        labels = {
            'file': 'تحميل المرفق',
        }
        
        widgets = {
            'file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.doc,.docx,.xls,.xlsx,.jpg,.png',  
                'id': 'fileInput', 
            }),
        }

        


class TransactionStatusForm(forms.ModelForm):
    class Meta:
        model = TransactionStatus
        fields = ['status_name', 'status_description']
        labels = {
            'status_name': 'اسم الحالة',
            'status_description': 'وصف الحالة',
        }
        widgets = {
            'status_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسم الحالة',
            }),
            'status_description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل وصف الحالة',
            }),
        }

class WorkflowForm(forms.ModelForm):
    class Meta:
        model = Workflow
        fields = ['workflow_name', 'workflow_description', 'is_active']
        labels = {
            'workflow_name': 'اسم سير العمل',
            'workflow_description': 'وصف سير العمل',
            'is_active': 'نشط',
        }
        widgets = {
            'workflow_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسم سير العمل',
                'dir': 'rtl',
                'autocomplete': 'off',
            }),
            'workflow_description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل وصف سير العمل',
                'dir': 'rtl',
                'autocomplete': 'off',
                'rows': 3,
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }



        
class TransactionPathForm(forms.ModelForm):
    class Meta:
        model = TransactionPath
        fields = [
            'parent',
            'workflow',
            'organization_structure',
            'employee',
            'step_name',
            'sequence',
        ]
        labels = {
            'parent': 'مسار الأب',
            'workflow': 'سير العمل',
            'organization_structure': 'هيكل المؤسسة',
            'employee': 'الموظف',
            'step_name': 'اسم المسار',
            'sequence': 'التسلسل',
        }
        widgets = {
            'parent': forms.Select(attrs={
                'class': 'form-control',
            }),
            'workflow': forms.HiddenInput(),  # إخفاء الحقل
            'organization_structure': forms.Select(attrs={
                'class': 'form-control',
            }),
            'employee': forms.Select(attrs={
                'class': 'form-control',
            }),
            'step_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسم المسار',
            }),
            'sequence': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل التسلسل',
            }),
        }




from django import forms
from .models import DynamicField
from django import forms
from .models import DynamicField

class DynamicFieldForm(forms.ModelForm):
    options = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': "أدخل الخيارات مفصولة بفاصلة مثل: خيار1, خيار2"
        }),
        help_text="فقط لحقول القوائم المنسدلة وزر الاختيار"
    )
    
    allowed_extensions_input = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': "أدخل الامتدادات مفصولة بفاصلة مثل: pdf,jpg,png"
        }),
        help_text="فقط لأنواع الملفات والصور"
    )

    class Meta:
        model = DynamicField
        fields = '__all__'
        widgets = {
            'field_type': forms.Select(attrs={
                'onchange': "toggleFieldOptions()",  
            }),
            'default_value': forms.TextInput(attrs={
                'placeholder': "القيمة الافتراضية (اختياري)"
            }),
        }
        labels = {
            'auto_date': 'تاريخ تلقائي',
            'auto_datetime': 'تاريخ ووقت تلقائي'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        if self.instance.pk:
            self.fields['options'].initial = ','.join(self.instance.options or [])
            self.fields['allowed_extensions_input'].initial = ','.join(self.instance.allowed_extensions or [])

        self.fields['max_length'].required = False
        self.fields['default_value'].required = False

    def clean(self):
        cleaned_data = super().clean()
        field_type = cleaned_data.get('field_type')
        options = cleaned_data.get('options')
        allowed_extensions = cleaned_data.get('allowed_extensions_input')

        if field_type in ['dropdown', 'radio']:
            if not options:
                self.add_error('options', 'هذا الحقل مطلوب لهذا النوع')
            else:
                cleaned_data['options'] = [opt.strip() for opt in options.split(',')]

        if field_type in ['file', 'image']:
            if not allowed_extensions:
                self.add_error('allowed_extensions_input', 'هذا الحقل مطلوب لهذا النوع')
            else:
                exts = [ext.strip().lower() for ext in allowed_extensions.split(',')]
                cleaned_data['allowed_extensions'] = exts

        if field_type in ['auto_date', 'auto_datetime']:
            cleaned_data['required'] = False  
            cleaned_data['default_value'] = '' 

        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        
        if self.cleaned_data['field_type'] in ['auto_date', 'auto_datetime']:
            instance.default_value = None
            instance.required = False
            
        if commit:
            instance.save()
        return instance


class DynamicForm(forms.Form):
    def __init__(self, *args, **kwargs):
        dynamic_fields = kwargs.pop('dynamic_fields', [])
        super(DynamicForm, self).__init__(*args, **kwargs)

        for field in dynamic_fields:
            field_name = field.field_name
            field_type = field.field_type

            if field_type == 'INT':
                self.fields[field_name] = forms.IntegerField(label=field_name)
            elif field_type == 'VARCHAR':
                self.fields[field_name] = forms.CharField(label=field_name, max_length=255)
            elif field_type == 'TEXT':
                self.fields[field_name] = forms.CharField(label=field_name, widget=forms.Textarea)
            elif field_type == 'FLOAT':
                self.fields[field_name] = forms.FloatField(label=field_name)
            elif field_type == 'BOOLEAN':
                self.fields[field_name] = forms.BooleanField(label=field_name, required=False)
            elif field_type == 'DATE':
                self.fields[field_name] = forms.DateField(label=field_name, widget=forms.DateInput(attrs={'type': 'date'}))
            elif field_type == 'DATETIME':
                self.fields[field_name] = forms.DateTimeField(label=field_name, widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}))





# forms.py
from django.forms import modelformset_factory
from .models import TransactionPath

TransactionPathFormSet = modelformset_factory(TransactionPath, form=TransactionPathForm, extra=1)
