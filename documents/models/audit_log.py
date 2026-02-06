import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class AuditLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Who performed the action
    actor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="+"
    )

    # What happened
    action = models.CharField(max_length=50)

    # What object was affected
    entity_type = models.CharField(max_length=20)  # file | folder | version
    entity_id = models.UUIDField()

    # Optional context
    metadata = models.JSONField(blank=True, default=dict)

    # When
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["entity_type", "entity_id"]),
            models.Index(fields=["action"]),
        ]

    def __str__(self):
        return f"{self.actor} {self.action} {self.entity_type}:{self.entity_id}"
