from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_project, name='create_project'),
    path('my-projects/', views.my_projects, name='my_projects'),
    path('coordinator/', views.coordinator_dashboard, name='coordinator_dashboard'),
    path(
    'coordinator/assign/',
    views.assign_project,
    name='assign_project'
    ),
    path(
        'checkpoint/<int:checkpoint_id>/submit/',
        views.submit_checkpoint,
        name='submit_checkpoint'
    ),
    
]