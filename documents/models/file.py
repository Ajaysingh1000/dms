import uuid
from django.db import models
from django.contrib.auth import get_user_model
from accounts.models import Source

User = get_user_model()

def get_default_source():
    return Source.objects.get(name="Documents").id

class File(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    name = models.CharField(max_length=255)

    source = models.ForeignKey(
        "accounts.Source",
        on_delete=models.PROTECT,
        related_name="files",
        default=get_default_source,
        help_text="Governance source this file belongs to"
    )

    folder = models.ForeignKey(
        "documents.Folder",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="files"
        
    )

    # Explicit business "current version"
    current_version = models.ForeignKey(
        "documents.FileVersion",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+"
    )

    # content_type = models.CharField(max_length=100, blank=True)
    # size = models.BigIntegerField(null=True, blank=True)

    # Updated on:
    # - upload new version
    # - rename
    # - set current version
    # - move file
    last_modified_at = models.DateTimeField(null=True, blank=True)

    last_modified_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+"
    )

    is_deleted = models.BooleanField(default=False)
    # First version upload date (never changes)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["folder", "name"],
                condition=models.Q(is_deleted=False),
                name="unique_file_name_in_folder"
            )
        ]

    def __str__(self):
        return self.name



