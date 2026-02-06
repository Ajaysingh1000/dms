import uuid
from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator

User = get_user_model()


meta_tag_value_validator = RegexValidator(
    regex=r"^[A-Za-z0-9 _-]+$",
    message="Meta-tag value can contain only letters, numbers, spaces, hyphens, and underscores."
)


class FileMetaTagValue(models.Model):
    """
    Stores the value of a meta-tag for a specific file.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    file = models.ForeignKey(
        "documents.File",
        on_delete=models.CASCADE,
        related_name="meta_tag_values",
        help_text="File this meta-tag value belongs to"
    )

    meta_tag = models.ForeignKey(
        "documents.MetaTag",
        on_delete=models.CASCADE,
        related_name="file_values",
        help_text="Meta-tag definition"
    )

    value = models.CharField(
        max_length=255,
        validators=[meta_tag_value_validator],
        help_text="User-provided value for the meta-tag"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+"
    )

    class Meta:
        unique_together = (
            ("file", "meta_tag"),  # 🔒 One value per meta-tag per file
        )
        indexes = [
            models.Index(fields=["meta_tag", "value"]),  # 🔍 search
            models.Index(fields=["file"]),
        ]
        ordering = ["meta_tag__name"]

    def __str__(self):
        return f"{self.file.name} | {self.meta_tag.key} = {self.value}"
