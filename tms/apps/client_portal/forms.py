from django import forms
from .models import Client
from django.core.exceptions import ValidationError

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['client_name', 'client_email', 'client_phone', 'client_address', 'client_password']
        widgets = {
            'client_password': forms.PasswordInput(),  # لجعل حقل كلمة المرور مخفيًا
        }
        labels = {
            'client_name': 'الاسم',
            'client_email': 'الايميل',
            'client_phone': 'رقم الهاتف',
            'client_address': 'الموقع',
            'client_password': 'كلمة السر',
        }

    def clean_client_email(self):
        email = self.cleaned_data.get('client_email')
        if Client.objects.filter(client_email=email).exists():
            raise ValidationError("هذا البريد الإلكتروني مسجل مسبقًا.")
        return email
    

    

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



from django import forms

class LoginForm(forms.Form):
    email = forms.EmailField(label="البريد الإلكتروني", widget=forms.EmailInput(attrs={"class": "form-control"}))
    password = forms.CharField(label="كلمة المرور", widget=forms.PasswordInput(attrs={"class": "form-control"}))
