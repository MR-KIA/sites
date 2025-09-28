from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),  # <-- اضافه شد
    path("api/core/", include("core.api_urls")),
    path("api/billing/", include("billing.api_urls")),
    path("", include("core.ui_urls")),  # name='dashboard'
]
