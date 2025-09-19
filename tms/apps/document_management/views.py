from django.shortcuts import render

def document_dashboard(request):
    return render(request, 'document_management/document_management.html')
