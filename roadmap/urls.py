from django.urls import path
from . import views

urlpatterns = [
    path('', views.career_paths, name='career_paths'),
    path('path/<int:path_id>/', views.roadmap_view, name='roadmap_view'),
    path('progress/', views.progress_dashboard, name='progress_dashboard'),
    path('toggle-milestone/<int:milestone_id>/', views.toggle_milestone, name='toggle_milestone'),
]
