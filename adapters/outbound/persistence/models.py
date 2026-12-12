from django.db import models


class TaskRecord(models.Model):
    id = models.UUIDField(primary_key=True, editable=False)
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=500, blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at", "id")
