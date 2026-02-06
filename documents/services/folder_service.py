from django.shortcuts import get_object_or_404
from documents.models import Folder, File, FileVersion
from django.db import transaction
from django.utils import timezone
from documents.services.audit_service import log_event
from django.db import IntegrityError
from accounts.models import Source

def create_folder(*, name, source_id, parent_id=None, user=None) -> Folder:
    """
    Create a folder under a source (and optional parent)
    """

    source = get_object_or_404(
        Source,
        id=source_id,
    )

    parent = None
    if parent_id:
        parent = get_object_or_404(
            Folder,
            id=parent_id,
            is_deleted=False
        )
    
        if parent.source_id != source.id:
            raise ValueError("Parent folder belongs to a different source")

    exists = Folder.objects.filter(
        name=name,
        parent=parent,
        source=source,
        is_deleted=False
    ).exists()

    if exists:
        raise ValueError("The folder name already exists in the selected location.")

    
    folder = Folder.objects.create(
        name=name,
        source=source,
        parent=parent,
        created_by=user if user and user.is_authenticated else None
    )
    
    log_event(
        actor=user,
        action="FOLDER_CREATED",
        entity_type="folder",
        entity_id=folder.id,
        metadata={"source_id": str(source.id)},
    )

    return folder

def rename_folder(*, folder_id, new_name, user=None) -> Folder:
    folder = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=False
    )

    exists = Folder.objects.filter(
        name=new_name,
        parent=folder.parent,
        is_deleted=False
    ).exclude(id=folder_id).exists()

    if exists:
        raise ValueError("The folder name already exists in the selected location.")
    
    try:
        folder.name = new_name
        folder.save(update_fields=["name"])
    except IntegrityError:
        raise ValueError("The folder name already exists in the selected location.")
    
    log_event(
        actor=user,
        action="FOLDER_RENAMED",
        entity_type="folder",
        entity_id=folder.id,
    )
    return folder

def delete_folder(*, folder_id) -> None:
    folder = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=False
    )

    folder.is_deleted = True
    folder.save(update_fields=["is_deleted"])

def list_root_folders():
    """
    Folders with no parent (root level).
    """
    return Folder.objects.filter(
        parent__isnull=True,
        is_deleted=False
    ).order_by("name")

def list_child_folders(*, folder_id):
    """
    Immediate children of a folder.
    """
    parent = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=False
    )

    return Folder.objects.filter(
        parent=parent,
        is_deleted=False
    ).order_by("name")

def _get_descendant_folders(folder):
    """
    Returns a list of all descendant folders (DFS).
    """
    descendants = []
    stack = [folder]

    while stack:
        current = stack.pop()
        children = list(
            current.children.filter(is_deleted=False)
        )
        descendants.extend(children)
        stack.extend(children)

    return descendants

# @transaction.atomic
# def delete_folder_cascade(*, folder_id):
#     """
#     Soft delete a folder and everything under it.
#     """

#     root_folder = get_object_or_404(
#         Folder,
#         id=folder_id,
#         is_deleted=False
#     )

#     # 1. Get all descendant folders
#     descendant_folders = _get_descendant_folders(root_folder)

#     # Include root folder
#     all_folders = [root_folder] + descendant_folders

#     folder_ids = [f.id for f in all_folders]

#     # 2. Soft delete all folders
#     Folder.objects.filter(id__in=folder_ids).update(is_deleted=True)

#     # 3. Soft delete all files under these folders
#     File.objects.filter(
#         folder_id__in=folder_ids,
#         is_deleted=False
#     ).update(is_deleted=True)

@transaction.atomic
def delete_folder_cascade(*, folder_id, user):
    root_folder = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=False
    )

    now = timezone.now()

    # 1️⃣ Get all descendant folders
    descendant_folders = _get_descendant_folders(root_folder)
    all_folders = [root_folder] + descendant_folders
    folder_ids = [f.id for f in all_folders]

    # 2️⃣ Get ALL files FIRST (before updating)
    file_ids = list(
        File.objects.filter(
            folder_id__in=folder_ids,
            is_deleted=False
        ).values_list("id", flat=True)
    )

    # 3️⃣ Soft delete folders
    Folder.objects.filter(id__in=folder_ids).update(is_deleted=True)

    # 4️⃣ Soft delete files
    File.objects.filter(id__in=file_ids).update(
        is_deleted=True,
        last_modified_at=now,
        last_modified_by=user,
    )

    # 5️⃣ Soft delete ALL versions of those files
    FileVersion.objects.filter(
        file_id__in=file_ids,
        is_deleted=False
    ).update(is_deleted=True)

    log_event(
        actor=user,
        action="FOLDER_DELETED",
        entity_type="folder",
        entity_id=root_folder.id,
    )

    return root_folder
