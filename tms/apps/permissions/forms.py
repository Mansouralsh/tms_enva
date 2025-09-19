
# from django import forms
# from apps.core.models import OrganizationStructure

# class OrganizationStructureForm(forms.ModelForm):
#     class Meta:
#         model = OrganizationStructure
#         fields = [ 'name', 'parent','organization']
#         labels = {
           
#             'name': 'النوع',
#             'parent': 'الهيكل الأب',
#             'organization':'المؤسسة'
            
#         }


from django import forms
from apps.core.models import OrganizationStructure, Organization

class OrganizationStructureForm(forms.ModelForm):
    class Meta:
        model = OrganizationStructure
        fields = ['name', 'parent']  # إزالة `organization` لأنه سيتم تعيينه تلقائيًا





