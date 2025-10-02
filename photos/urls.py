from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django_registration.backends.one_step.views import RegistrationView
from photoapp.views import logout_view  

urlpatterns = [
    path("admin/", admin.site.urls),

    # App routes
    path("", include("photoapp.urls")),

    # ✅ Registration using your existing template
    path(
        "accounts/register/",
        RegistrationView.as_view(
            success_url="/",
            template_name="registration/registration_form.html"
        ),
        name="register"
    ),

    path("accounts/", include("django_registration.backends.one_step.urls")),

    # Auth but override logout
    path("accounts/logout/", logout_view, name="logout"),
    path("accounts/", include("django.contrib.auth.urls")),
]

# Serve media in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
