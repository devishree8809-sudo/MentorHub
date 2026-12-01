
from django.contrib import admin
from django.urls import path, include
from accounts import views as account_views

urlpatterns = [
    path('', account_views.dashboard, name='home'),
    path('admin/', admin.site.urls),

    path(
        'admin-dashboard/',
        account_views.custom_admin_dashboard,
        name='custom_admin_dashboard'
    ),

    path('accounts/', include('accounts.urls')),
    path('projects/', include('projects.urls')),
    path('reviews/', include('reviews.urls')),
]
