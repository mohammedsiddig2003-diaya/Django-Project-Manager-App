from django.urls import path
from .views import (
    ProjectListView, ProjectCreateView, ProjectUpdateView, ProjectDeleteView,
    TaskCreateView, TaskUpdateView, TaskDeleteView,
)

urlpatterns = [
    path('', ProjectListView.as_view(), name='project_list'),
    path('create/', ProjectCreateView.as_view(), name='project_create'),
    path('<int:pk>/update/', ProjectUpdateView.as_view(), name='project_update'),
    path('<int:pk>/delete/', ProjectDeleteView.as_view(), name='project_delete'),

    path('task/create/', TaskCreateView.as_view(), name='Task_create'),
    path('task/<int:pk>/update/', TaskUpdateView.as_view(), name='Task_update'),
    path('task/<int:pk>/delete/', TaskDeleteView.as_view(), name='Task_delete'),
]