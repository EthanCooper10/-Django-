from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('apps.authentication.urls')),
    path('profile/', include('apps.user_profile.urls')),
    path('jobs/', include('apps.job_matching.urls')),
    path('data/', include('apps.data_collection.urls')),
    path('visualization/', include('apps.data_visualization.urls')),
    path('admin_management/', include('apps.admin_management.urls')),
]