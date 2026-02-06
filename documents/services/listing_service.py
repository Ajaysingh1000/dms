from documents.models import File, Folder, FileTag
from django.shortcuts import get_object_or_404
from documents.services.favorite_service import annotate_is_favorite
from django.db.models import Prefetch


def list_root_items(user,request):
    """
    Returns files and folders at root level.
    """
    source_id = request.query_params.get("source_id")
    
    folders = Folder.objects.filter(
        source_id=source_id,
        parent__isnull=True,
        is_deleted=False
    ).order_by("created_at")

    files = (File.objects.filter(
        source_id=source_id,
        folder__isnull=True,
        is_deleted=False
    )
    .select_related("current_version")
    .prefetch_related(
        Prefetch(
            "tags",
            queryset=FileTag.objects.only("name")
        )
    )
    .order_by("-last_modified_at")
    )    

    files = annotate_is_favorite(files, user)

    return {
        "folders": [
            {
                "id": f.id,
                "name": f.name,
                "created_at": f.created_at,
            }
            for f in folders
        ],
        "files": [
            {
                "id": f.id,
                "name": f.name,
                "created_at": f.created_at,
                "last_modified_at": f.last_modified_at,
                "size": f.current_version.size,
                "current_version_id": f.current_version_id,
                "is_favorite":f.is_favorite,
                "tags":[t.name for t in f.tags.all()],
            }
            for f in files
        ],
    }

def list_folder_contents(*, folder_id, user):
    folder = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=False
    )

    folders = Folder.objects.filter(
        parent=folder,
        is_deleted=False
    ).order_by("created_at")

    files = (
        File.objects.filter(
            folder=folder,
            is_deleted=False
        )
        .select_related("current_version")
        .prefetch_related(
            Prefetch("tags",queryset=FileTag.objects.only("name")
        )
    )
    .order_by("-last_modified_at")
    )

    files = annotate_is_favorite(files, user)

    return {
        "folder": {
            "id": folder.id,
            "name": folder.name,
        },
        "folders": [
            {
                "id": f.id,
                "name": f.name,
                "created_at": f.created_at,
            }
            for f in folders
        ],
        "files": [
            {
                "id": f.id,
                "name": f.name,
                "created_at": f.created_at,
                "last_modified_at": f.last_modified_at,
                "size": f.current_version.size,
                "current_version_id": f.current_version_id,
                "is_favorite": f.is_favorite,
                "tags": [t.name for t in f.tags.all()]
            }
            for f in files
        ],
    }
