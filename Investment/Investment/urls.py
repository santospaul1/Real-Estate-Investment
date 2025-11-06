from django.urls import path, include
from core.custom_admin import custom_admin_site  # ✅ import our custom admin site
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", custom_admin_site.urls),  # ✅ use the custom admin
    path("api/", include("core.urls")),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
