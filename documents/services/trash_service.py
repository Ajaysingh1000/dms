from documents.models import Folder, File
from django.db.models import Q
from django.db.models import Prefetch
from documents.models import FileTag

# def list_trash_folders():
#     """
#     Deleted folders whose parent is not deleted.
#     These represent roots of deleted folder trees.
#     """
#     return Folder.objects.filter(
#         is_deleted=True
#     ).exclude(
#         parent__is_deleted=True
#     ).order_by("-created_at")

# def list_trash_files():
#     """
#     Deleted files that are not inside a deleted folder.
#     These were deleted individually.
#     """
#     return File.objects.filter(
#         is_deleted=True
#     ).exclude(
#         folder__is_deleted=True
#     ).order_by("-uploaded_at")


def list_trash_items():
    """
    Returns top-level deleted files and folders.
    Root-level items are included.
    Nested items under deleted parents are excluded.
    """

    deleted_files = (
        File.objects
        .filter(is_deleted=True)
        .filter(
            Q(folder__isnull=True) | Q(folder__is_deleted=False)
        )
        .select_related("current_version")
        .prefetch_related(
            Prefetch("tags",queryset=FileTag.objects.only("name"))
        )
        .order_by("last_modified_at")
    )

    deleted_folders = (
        Folder.objects
        .filter(is_deleted=True)
        .filter(
            Q(parent__isnull=True) | Q(parent__is_deleted=False)
        )
        .order_by("-created_at")
    )

    return {
        "files": [
            {
                "id": f.id,
                "name": f.name,
                "created_at": f.created_at,
                "last_modified_at": f.last_modified_at,
                "size": f.current_version.size,
                "current_version_id": f.current_version_id,
                "tags": [t.name for t in f.tags.all()]
            }
            for f in deleted_files
        ],
        "folders": [
            {
                "id": f.id,
                "name": f.name,
                "created_at": f.created_at,
            }
            for f in deleted_folders
        ]
    }

