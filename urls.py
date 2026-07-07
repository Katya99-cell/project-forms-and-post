from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

# Импортируем вашу функцию напрямую
from catalog.views import home_view 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Оставляем ТОЛЬКО вашу функцию на главном адресе
    path('', home_view, name='home'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
