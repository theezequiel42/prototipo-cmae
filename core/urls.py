from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from usuarios import views as usuarios_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('usuarios/', include('usuarios.urls')),
    path('consultas/', include('consultas.urls')),
    path('fila/', include('fila.urls')),
    path('dashboard/', usuarios_views.dashboard_cmae, name='dashboard_cmae'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
