from uuid import UUID

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST, require_safe

from app import build_task_service
from domain.entities import InvalidTaskError
from ports.inbound import TaskUseCases
from ports.outbound import TaskNotFoundError


def render_task_list(request, service: TaskUseCases, *, status: int = 200):
    tasks = service.list_all()
    completed = sum(task.completed for task in tasks)
    total = len(tasks)
    return render(
        request,
        "index.html",
        {
            "architecture": "Arquitectura hexagonal",
            "tasks": tasks,
            "total": total,
            "completed": completed,
            "pending": total - completed,
            "percent": round(completed * 100 / total) if total else 0,
            "draft_title": request.POST.get("title", "") if status == 400 else "",
            "draft_description": request.POST.get("description", "") if status == 400 else "",
        },
        status=status,
    )


@require_safe
def task_list(request):
    return render_task_list(request, build_task_service())


@require_POST
def task_create(request):
    service = build_task_service()
    try:
        service.create(request.POST.get("title", ""), request.POST.get("description", ""))
    except InvalidTaskError as error:
        messages.error(request, str(error))
        return render_task_list(request, service, status=400)
    messages.success(request, "Tarea registrada.")
    return redirect("task_list")


@require_POST
def task_edit(request, task_id: UUID):
    try:
        build_task_service().update(
            task_id, request.POST.get("title", ""), request.POST.get("description", "")
        )
    except (InvalidTaskError, TaskNotFoundError) as error:
        messages.error(request, str(error))
    else:
        messages.success(request, "Cambios guardados.")
    return redirect("task_list")


@require_POST
def task_complete(request, task_id: UUID):
    completed = request.POST.get("completed")
    if completed not in ("true", "false"):
        messages.error(request, "El estado de la tarea no es válido.")
        return redirect("task_list")
    try:
        build_task_service().set_completed(task_id, completed == "true")
    except TaskNotFoundError as error:
        messages.error(request, str(error))
    else:
        messages.success(request, "Tarea completada." if completed == "true" else "Tarea pendiente.")
    return redirect("task_list")


@require_POST
def task_delete(request, task_id: UUID):
    try:
        build_task_service().delete(task_id)
    except TaskNotFoundError as error:
        messages.error(request, str(error))
    else:
        messages.success(request, "Tarea eliminada.")
    return redirect("task_list")
