from django.shortcuts import get_object_or_404
from documents.models import File, FavoriteFile, FileTag
from django.utils import timezone
from django.db.models import Exists, OuterRef
from django.db.models import Prefetch

def mark_favorite(*, user, file_id):
    file_obj = get_object_or_404(
        File, 
        id=file_id,
        is_deleted=False
    )

    FavoriteFile.objects.get_or_create(
        user=user,
        file=file_obj
    )

    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user
    file_obj.save(update_fields=["last_modified_at", "last_modified_by"])
    return file_obj

def unmark_favorite(*, user, file_id):
    return FavoriteFile.objects.filter(
        user=user,
        file_id=file_id,
    ).delete()


def list_favorite_files(*, user):
    return (File.objects.filter(
        favorited_by__user = user,
        is_deleted=False
    )
    .select_related("current_version")
    .prefetch_related(
        Prefetch("tags",queryset=FileTag.objects.only("name"))
    )
    .order_by("-last_modified_at")
    )

def annotate_is_favorite(qs, user):
    return qs.annotate(
        is_favorite = Exists(
            FavoriteFile.objects.filter(
                user=user,
                file=OuterRef("pk")
            )
        )
    )