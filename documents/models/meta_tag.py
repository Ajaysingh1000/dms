import uuid
from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator

User = get_user_model()

meta_tag_key_validator = RegexValidator(
    regex=r'^[A-Za-z0-9_]+$',
    message="Meta tag key can contain only letters, numbers and underscores"
)


class MetaTag(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    name = models.CharField(
        max_length=100,
        validators=[meta_tag_key_validator],
        help_text="Display name of the meta-tag (e.g. Invoice Number)"
    )

    # Source → folder
    source = models.ForeignKey(
        "accounts.Source",
        on_delete=models.CASCADE,
        related_name="meta_tags",
        help_text="Source this meta-tag belongs to"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+"
    )

    class Meta:
        unique_together = (
            ("name", "source"),  # same key name not allowed in same source
        )
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.source.name})"
