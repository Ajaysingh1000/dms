import uuid
from django.db import models
from django.core.validators import RegexValidator


class FileTag(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    file = models.ForeignKey(
        "documents.File",
        on_delete=models.CASCADE,
        related_name="tags"
    )

    name = models.CharField(
        max_length=50,
        validators=[
            RegexValidator(
                regex=r"^[A-Za-z-0-9_-]+$",
                message="Tags can only contains letters, numbers, spaces, hyphens, and underscores."
            )
        ]
    )
    created_at= models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("file","name")
        indexes = [
            models.Index(fields=["name"])
        ]

    def save(self, *args, **kwargs):
        self.name = self.name.lower().strip()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name