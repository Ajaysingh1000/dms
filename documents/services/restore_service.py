from django.shortcuts import get_object_or_404
from documents.models import File, Folder, FileVersion
from django.db import transaction
from django.utils import timezone
from documents.services.audit_service import log_event


# @transaction.atomic
# def restore_file(*, file_id):
#     file_obj = get_object_or_404(
#         File,
#         id=file_id,
#         is_deleted=True
#     )

#     file_obj.is_deleted = False
#     file_obj.save(update_fields=["is_deleted"])

@transaction.atomic
def restore_file(*, file_id, user):
    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=True
    )

    # ❌ Cannot restore if parent folder is still deleted
    if file_obj.folder and file_obj.folder.is_deleted:
        raise ValueError("Parent folder must be restored first.")

    now = timezone.now()

    # Restore file
    file_obj.is_deleted = False
    file_obj.last_modified_at = now
    file_obj.last_modified_by = user
    file_obj.save(
        update_fields=[
            "is_deleted",
            "last_modified_at",
            "last_modified_by",
        ]
    )

    # Restore all versions
    FileVersion.objects.filter(
        file=file_obj,
        is_deleted=True
    ).update(is_deleted=False)

    log_event(
        actor=user,
        action="FOLDER_RESTORED",
        entity_type="folder",
        entity_id=file_id,
    )

    return file_obj


def _get_descendant_folders(folder):
    descendants = []
    stack = [folder]

    while stack:
        current = stack.pop()
        children = list(current.children.all())
        descendants.extend(children)
        stack.extend(children)

    return descendants

# @transaction.atomic
# def restore_folder_tree(*, folder_id):
#     root_folder = get_object_or_404(
#         Folder,
#         id=folder_id,
#         is_deleted=True
#     )

#     # 1. Get entire subtree
#     descendant_folders = _get_descendant_folders(root_folder)
#     all_folders = [root_folder] + descendant_folders

#     folder_ids = [f.id for f in all_folders]

#     # 2. Restore folders
#     Folder.objects.filter(id__in=folder_ids).update(is_deleted=False)

#     # 3. Restore files under these folders
#     File.objects.filter(
#         folder_id__in=folder_ids
#     ).update(is_deleted=False)

@transaction.atomic
def restore_folder(*, folder_id, user):
    root_folder = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=True
    )

    # Cannot restore if parent folder is still deleted
    if root_folder.parent and root_folder.parent.is_deleted:
        raise ValueError("Parent folder must be restored first.")

    now = timezone.now()

    # Get all descendant folders (including self)
    descendant_folders = _get_descendant_folders(root_folder)
    all_folders = [root_folder] + descendant_folders
    folder_ids = [f.id for f in all_folders]

    # Restore folders
    Folder.objects.filter(id__in=folder_ids).update(is_deleted=False)

    # Restore files
    file_ids = list(
        File.objects.filter(
            folder_id__in=folder_ids,
            is_deleted=True
        ).values_list("id", flat=True)
    )

    File.objects.filter(id__in=file_ids).update(
        is_deleted=False,
        last_modified_at=now,
        last_modified_by=user,
    )

    # Restore versions
    FileVersion.objects.filter(
        file_id__in=file_ids,
        is_deleted=True
    ).update(is_deleted=False)

    log_event(
        actor=user,
        action="FOLDER_RESTORED",
        entity_type="folder",
        entity_id=folder_id,
    )

    return root_folder
