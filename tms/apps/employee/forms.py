from django.shortcuts import render, get_object_or_404, redirect
from apps.core.models import ClientTransaction, TransactionStatus , TransactionEvent
from django import forms
from django import forms
from .models import TransactionEvent, TransactionStatus

from apps.transaction_management.forms import AttachmentForm

class TransactionUpdateForm(forms.ModelForm):
    class Meta:
        model = TransactionEvent
        fields = ['status']
        labels = {'status': 'حالة المعاملة'}
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

    status = forms.ModelChoiceField(
        queryset=TransactionStatus.objects.all(),
        empty_label="اختر الحالة",
        widget=forms.Select(attrs={'class': 'form-control'})
    )



def transaction_detail(request, transaction_id):
    transaction = get_object_or_404(ClientTransaction, client_transaction_id=transaction_id)
    
    if request.method == 'POST':
        form = TransactionUpdateForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            return redirect('client_transactions_list')  
    else:
        form = TransactionUpdateForm(instance=transaction)

    return render(request, 'transaction_detail.html', {'transaction': transaction, 'form': form})
