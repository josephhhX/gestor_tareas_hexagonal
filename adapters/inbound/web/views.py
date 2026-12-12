from django.shortcuts import render
from django.views.decorators.http import require_safe


@require_safe
def task_list(request):
    # La pantalla arranca vacía hasta conectar los casos de uso.
    return render(
        request,
        "index.html",
        {
            "architecture": "Arquitectura hexagonal",
            "tasks": (),
            "total": 0,
            "completed": 0,
            "pending": 0,
            "percent": 0,
        },
    )
