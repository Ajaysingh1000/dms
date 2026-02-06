import uuid
from django.db import models
from django.contrib.auth import get_user_model
from accounts.models import Source

User = get_user_model()

def get_default_source():
    return Source.objects.get(name="Documents").id

class Folder(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    name = models.CharField(max_length=255)

    source = models.ForeignKey(
        "accounts.Source",
        on_delete=models.PROTECT,
        related_name="folders",
        default=get_default_source,
        help_text="Governance source this folder belongs to"
    )

    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="children"
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["parent", "name"],
                condition=models.Q(is_deleted=False),
                name="unique_active_folder_per_parent"
            )
        ]

    def __str__(self):
        return self.name