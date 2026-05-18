from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.documents.urls')),
    path('accounts/', include('apps.accounts.urls')),
]

# Serve media files and static files during local development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    # Standard fallback to ensure media is served in dev-like modes if debug is toggled off
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
