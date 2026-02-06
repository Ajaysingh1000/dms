from django.shortcuts import get_object_or_404
from documents.models import (
    File,
    Folder, 
    FileVersion,
    MetaTag,
    File,
    FileMetaTagValue  
)
from accounts.models import Source
from django.db import transaction, IntegrityError
from django.utils import timezone
from documents.services.audit_service import log_event
from documents.services.file_version_service import upload_new_version
import os


class DuplicateFileError(Exception):
    def __init__(self, file):
        self.file = file

class DuplicateFileNameError(Exception):
    pass

@transaction.atomic
def create_file(*, name=None, source_id, uploaded_file, folder_id=None, user=None) -> File:
    folder = None
    print(folder_id)

    if folder_id:
        folder = get_object_or_404(
            Folder,
            id=folder_id,
            is_deleted=False
        )
        source = folder.source
    else:
        if not source_id:
            raise ValueError("source_id is required when folder is not provided")
        
        source = get_object_or_404(Source, id=source_id)
    
    file_name = name or os.path.basename(uploaded_file.name)

    
    existing_file = File.objects.filter(
        name=file_name,
        source=source,
        folder=folder,
        is_deleted=False
    ).first()

    if existing_file:
        raise DuplicateFileError(existing_file)

    # content_type = mimetypes.guess_type(uploaded_file.name)[0] or "application/octet-stream"

    file_obj = File.objects.create(
        name=file_name,
        source=source,
        folder=folder,
        created_at=timezone.now(),
        last_modified_at=timezone.now(),
        last_modified_by=user,
    )

    try:
        version = upload_new_version(
            file_obj=file_obj,
            uploaded_file=uploaded_file,
            user=user,
            set_as_current=True
        )
    except Exception:
        raise

    log_event(
        actor=user,
        action="FILE_CREATED",
        entity_type="file",
        entity_id=file_obj.id,
        metadata={
            "source_id": str(source.id),
            "folder_id": str(folder.id) if folder else None,
        }
    )

    return file_obj, version

def get_file(*, file_id) -> File:
    return get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

# def delete_file(*, file_id) -> None:
#     file_obj = get_object_or_404(
#         File,
#         id=file_id,
#         is_deleted=False
#     )

#     file_obj.is_deleted = True
#     file_obj.save(update_fields=["is_deleted"])

@transaction.atomic
def delete_file(*, file_id, user):
    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    # Soft delete file
    file_obj.is_deleted = True
    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user if user.is_authenticated else None
    file_obj.save(
        update_fields=[
            "is_deleted",
            "last_modified_at",
            "last_modified_by",
        ]
    )

    log_event(
        actor=user,
        action="FILE_DELETED",
        entity_type="file",
        entity_id=file_obj.id,
    )
    # Soft delete ALL versions
    FileVersion.objects.filter(
        file=file_obj,
        is_deleted=False
    ).update(is_deleted=True)

    return file_obj


def list_root_files():
    """
    Files that are not inside any folder.
    """
    return File.objects.filter(
        folder__isnull=True,
        is_deleted=False
    ).order_by("-uploaded_at")

def list_files_in_folder(*, folder_id):
    """
    Files that belong to a specific folder.
    """
    folder = get_object_or_404(
        Folder,
        id=folder_id,
        is_deleted=False
    )

    return File.objects.filter(
        folder=folder,
        is_deleted=False
    ).order_by("-uploaded_at")

def move_file(*, file_id, target_folder_id=None) -> File:
    """
    Move a file to another folder or to root.
    """

    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    # Move to root
    if target_folder_id is None:
        file_obj.folder = None

    # Move to another folder
    else:
        target_folder = get_object_or_404(
            Folder,
            id=target_folder_id,
            is_deleted=False
        )
        file_obj.folder = target_folder

    file_obj.save(update_fields=["folder"])
    return file_obj

def rename_file(*, file_id, new_name, user=None) -> File:
    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    exists = File.objects.filter(
        name=new_name,
        folder=file_obj.folder,
        is_deleted=False
    ).exclude(id=file_obj.id).exists()

    if exists:
        raise DuplicateFileNameError("The file name already exists in the selected location.")

    try:
        file_obj.name = new_name
        file_obj.last_modified_by = user
        file_obj.save(update_fields=["name", "last_modified_by"])
    except IntegrityError:
        raise DuplicateFileNameError("The file name already exists in the selected location.")
    
    log_event(
        actor=user,
        action="FILE_RENAMED",
        entity_type="file",
        entity_id=file_obj.id,
    )

    return file_obj

@transaction.atomic
def add_meta_tag_value(*, file_id, meta_tag_id, value, user=None) -> FileMetaTagValue:
    """
    Attach a meta-tag value to a file.
    """

    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    meta_tag = get_object_or_404(
        MetaTag,
        id=meta_tag_id
    )

    # 🔒 Source consistency check
    # if file_obj.source_id != meta_tag.source_id:
    #     raise ValueError("Meta-tag does not belong to the file's source")

    try:
        meta_value = FileMetaTagValue(
            file=file_obj,
            meta_tag=meta_tag,
            value=value,
            created_by=user if user and user.is_authenticated else None,
        )
        meta_value.full_clean()
        meta_value.save()
    except IntegrityError:
        raise ValueError("Meta-tag already exists for this file")

    # 🔄 Update file modified timestamp
    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user if user and user.is_authenticated else None

    file_obj.save(update_fields=["last_modified_at", "last_modified_by"])

    # 🧾 Audit
    log_event(
        actor=user,
        action="META_TAG_VALUE_ADDED",
        entity_type="file",
        entity_id=file_obj.id,
        metadata={
            "meta_tag_id": str(meta_tag.id),
            "value": value,
        }
    )

    return meta_value


@transaction.atomic
def update_meta_tag_value(*, file_id, meta_tag_id, value, user=None) -> FileMetaTagValue:
    """
    Update the value of an existing meta-tag on a file.
    """

    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    meta_tag = get_object_or_404(
        MetaTag,
        id=meta_tag_id
    )

    # 🔒 Source consistency check
    # if file_obj.source_id != meta_tag.source_id:
    #     raise ValueError("Meta-tag does not belong to the file's source")

    meta_value = get_object_or_404(
        FileMetaTagValue,
        file=file_obj,
        meta_tag=meta_tag,
    )

    meta_value.value = value
    meta_value.full_clean()   # 🔥 triggers regex validation
    meta_value.save(update_fields=["value", "updated_at"])

    # 🔄 Update file modified timestamp
    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user if user and user.is_authenticated else None
    file_obj.save(update_fields=["last_modified_at", "last_modified_by"])

    # 🧾 Audit
    log_event(
        actor=user,
        action="META_TAG_VALUE_UPDATED",
        entity_type="file",
        entity_id=file_obj.id,
        metadata={
            "meta_tag_id": str(meta_tag.id),
            "new_value": value,
        }
    )

    return meta_value

@transaction.atomic
def delete_meta_tag_value(*, file_id, meta_tag_id, user=None):
    """
    Remove a meta-tag value from a file.
    """
    
    file_obj = get_object_or_404(
        File, 
        id=file_id,
        is_deleted=False
    )

    meta_tag = get_object_or_404(
        MetaTag,
        id=meta_tag_id
    )

    # if file_obj.source_id != meta_tag.source_id:
    #     raise ValueError("Meta-tag does not belong to the file's source")
    
    meta_value = get_object_or_404(
        FileMetaTagValue,
        file=file_obj,
        meta_tag=meta_tag,
    )

    meta_value.delete()

    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user if user and user.is_authenticated else None
    file_obj.save(update_fields=["last_modified_at", "last_modified_by"])

    log_event(
        actor=user,
        action="META_TAG_VALUE_DELETED",
        entity_type="file",
        entity_id=file_obj.id,
        metadata={
            "meta_tag_id": str(meta_tag.id),
        }
    )

def list_file_meta_tags(*, file_id):
    """
    List all meta-tags and their values for a file.
    """

    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    return (
        FileMetaTagValue.objects
        .select_related("meta_tag")
        .filter(file=file_obj)
        .order_by("meta_tag__name")
    )
