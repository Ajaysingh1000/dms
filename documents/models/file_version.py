import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


def file_version_upload_path(instance, filename):
    # Example:
    # files/<file_id>/versions/v3/report.pdf
    return f"files/{instance.file_id}/versions/v{instance.version_number}/{filename}"


class FileVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    file = models.ForeignKey(
        "documents.File",
        on_delete=models.CASCADE,
        related_name="versions"
    )

    # v1, v2, v3...
    version_number = models.PositiveIntegerField()

    # Actual file content (stored on disk, path stored in DB)
    binary = models.FileField(upload_to=file_version_upload_path)

    # Binary metadata (per version)
    size = models.BigIntegerField()
    content_type = models.CharField(max_length=100)

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    is_deleted = models.BooleanField(default=False)

    class Meta:
        unique_together = ("file", "version_number")
        ordering = ["-version_number"]

    def __str__(self):
        return f"{self.file.name} (v{self.version_number})"
