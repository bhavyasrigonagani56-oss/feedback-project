"""
URL configuration for my_tennis_club project.
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.views.generic import TemplateView
from django.views.static import serve
from django.conf import settings
import os

urlpatterns = [
    path('admin/', admin.site.urls),
    path('members/', include('members.urls')),
    path('api/', include('feedback.urls')),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    # Serve static files (CSS, images) directly from the root for development
    re_path(r'^(?P<path>.*)$', serve, {
        'document_root': os.path.join(settings.BASE_DIR, 'frontend'),
    }),
]