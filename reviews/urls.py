
from django.urls import path
from . import views

urlpatterns = [
    path('projects/', views.mentor_projects, name='mentor_projects'),

    path(
        'add/<int:project_id>/',
        views.add_review,
        name='add_review'
    ),

    path(
        'checkpoint/<int:checkpoint_id>/review/',
        views.review_checkpoint,
        name='review_checkpoint'
    ),
]
