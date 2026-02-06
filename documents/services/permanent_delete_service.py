import os
from django.shortcuts import get_object_or_404
from documents.models import File, Folder, FileVersion
from django.db import transaction
from documents.services.audit_service import log_event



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
# def permanently_delete_file(*, file_id):
#     file_obj = get_object_or_404(
#         File,
#         id=file_id,
#         is_deleted=True
#     )

#     # Delete physical file first
#     if file_obj.file and os.path.exists(file_obj.file.path):
#         os.remove(file_obj.file.path)

#     # Delete DB record
#     file_obj.delete()

# @transaction.atomic
# def permanently_delete_folder_tree(*, folder_id):
#     root_folder = get_object_or_404(
#         Folder,
#         id=folder_id,
#         is_deleted=True
#     )

#     descendants = _get_descendant_folders(root_folder)
#     all_folders = [root_folder] + descendants
#     folder_ids = [f.id for f in all_folders]

#     # Get all files under the tree
#     files = File.objects.filter(folder_id__in=folder_ids)

#     # Delete physical files
#     for file_obj in files:
#         if file_obj.file and os.path.exists(file_obj.file.path):
#             os.remove(file_obj.file.path)

#     # Delete DB records
#     files.delete()
#     Folder.objects.filter(id__in=folder_ids).delete()

@transaction.atomic
def purge_file(*, file_id, user):
    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=True
    )

    # 1️⃣ Delete physical binaries
    versions = FileVersion.objects.filter(file=file_obj)

    for version in versions:
        if version.binary:
            try:
                os.remove(version.binary.path)
            except FileNotFoundError:
                pass
    log_event(
        actor=user,
        action="FILE_PURGED",
        entity_type="file",
        entity_id=file_obj.id,
    )


    # 2️⃣ Delete DB rows
    versions.delete()
    file_obj.delete()

@transaction.atomic
def purge_folder(*, folder_id, user):
    root_folder = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=True
    )

    # 1️⃣ Get full folder tree
    descendant_folders = _get_descendant_folders(root_folder)
    all_folders = [root_folder] + descendant_folders
    folder_ids = [f.id for f in all_folders]

    # 2️⃣ Get all files
    file_ids = list(
        File.objects.filter(
            folder_id__in=folder_ids
        ).values_list("id", flat=True)
    )

    # 3️⃣ Delete physical binaries
    versions = FileVersion.objects.filter(file_id__in=file_ids)

    for version in versions:
        if version.binary:
            try:
                os.remove(version.binary.path)
            except FileNotFoundError:
                pass
    
    log_event(
        actor=user,
        action="FOLDER_DELETED",
        entity_type="folder",
        entity_id=root_folder.id,
    )

    # 4️⃣ Delete DB rows (order matters)
    versions.delete()
    File.objects.filter(id__in=file_ids).delete()
    Folder.objects.filter(id__in=folder_ids).delete()
