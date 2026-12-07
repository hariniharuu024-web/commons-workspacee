from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Commons Workspace Administration"
admin.site.site_title = "Commons Workspace Admin"
admin.site.index_title = "Manage the workspace"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("cabins/", include("cabins.urls")),
    path("rooms/", include("rooms.urls")),
    path("it/", include("itsupport.urls")),
    path("cafeteria/", include("cafeteria.urls")),
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )