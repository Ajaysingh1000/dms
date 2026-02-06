import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class FavoriteFile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name="favorite_files",
        null=True,
        blank=True
    )

    file = models.ForeignKey(
        "documents.File",
        on_delete=models.CASCADE,
        related_name="favorited_by",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user","file")
        indexes = [
            models.Index(fields=["user"]),
        ]
    
    def __str__(self):
        return f"{self.user}{self.file}"