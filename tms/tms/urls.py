
from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('transaction_management/', include('apps.transaction_management.urls')),
    path('transactions/', include('apps.transaction_management.urls')),
    path('core', include('apps.core.urls')),

    path('client/', include('apps.client_portal.urls')),
    path('employee/', include('apps.employee.urls')),
    path('inquiries/', include('apps.inquiries.urls')),

    path('reporting/', include('apps.reporting.urls')),
    path('document-management/', include('apps.document_management.urls')),



    path('', include('apps.login_app.urls')),
    path('users/', include('apps.users.urls')),
    path('permissions/', include('apps.permissions.urls')),
    
    
]
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)