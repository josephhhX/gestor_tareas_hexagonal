from django.urls import path

from . import views

urlpatterns = [
    path("", views.task_list, name="task_list"),
    path("tareas/nueva/", views.task_create, name="task_create"),
    path("tareas/<uuid:task_id>/editar/", views.task_edit, name="task_edit"),
    path("tareas/<uuid:task_id>/estado/", views.task_complete, name="task_complete"),
    path("tareas/<uuid:task_id>/eliminar/", views.task_delete, name="task_delete"),
]
