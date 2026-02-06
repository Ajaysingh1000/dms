import mimetypes
from django.db import transaction
from django.utils import timezone
from django.shortcuts import get_object_or_404
from documents.services.audit_service import log_event

from documents.models import File, FileVersion

@transaction.atomic
def upload_new_version(*, file_obj, uploaded_file, user, set_as_current=False):
    """
    Uploads a new version for a file.
    If set_as_current=True, sets this version as current (used only for v1).
    """

    # Detect content type
    uploaded_content_type = (
        uploaded_file.content_type
        or mimetypes.guess_type(uploaded_file.name)[0]
        or "application/octet-stream"
    )

    # Enforce same content type if current version exists
    if file_obj.current_version:
        if file_obj.current_version.content_type != uploaded_content_type:
            raise ValueError(
                "Uploaded file should be the same type as the current file type."
            )

    # Determine next version number
    last_version = (
        FileVersion.objects
        .filter(file=file_obj)
        .order_by("-version_number")
        .first()
    )

    next_version_number = last_version.version_number + 1 if last_version else 1

    # Create version
    version = FileVersion.objects.create(
        file=file_obj,
        version_number=next_version_number,
        binary=uploaded_file,
        size=uploaded_file.size,
        content_type=uploaded_content_type,
        uploaded_by=user,
    )

    # Update file activity metadata
    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user 

    # Only FIRST upload sets current version automatically
    if set_as_current:
        file_obj.current_version = version

    update_fields = [
        "last_modified_at",
        "last_modified_by",
    ]

    if set_as_current:
        update_fields.append("current_version")

    file_obj.save(update_fields=update_fields)

    log_event(
        actor=user,
        action="VERSION_UPLOADED",
        entity_type="version",
        entity_id=version.id,
        metadata={
            "file_id": str(file_obj.id),
            "version_number": version.version_number,
        }
    )


    return version

@transaction.atomic
def set_current_version(*, file_id, version_id, user):
    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    version = get_object_or_404(
        FileVersion,
        id=version_id,
        file=file_obj,
        is_deleted=False
    )

    # If already current, do nothing (idempotent)
    if file_obj.current_version_id == version.id:
        return file_obj

    # Set current version
    file_obj.current_version = version
    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user

    file_obj.save(
        update_fields=[
            "current_version",
            "last_modified_at",
            "last_modified_by",
        ]
    )

    log_event(
        actor=user,
        action="VERSION_SET_CURRENT",
        entity_type="file",
        entity_id=file_obj.id,
        metadata={
            "version_id": str(version.id),
        }
    )


    return file_obj


def list_file_versions(*, file_id):
    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    versions = (
        FileVersion.objects
        .filter(file=file_obj, is_deleted=False)
        .order_by("-version_number")
    )

    if not versions.exists():
        return []

    latest_version_number = versions.first().version_number
    current_version_id = file_obj.current_version_id

    result = []

    for version in versions:
        result.append({
            "versionId": str(version.id),
            "versionNumber": version.version_number,
            "LastModified": version.uploaded_at,
            "Size": version.size,
            "IsLatest": version.version_number == latest_version_number,
            "IsCurrent": version.id == current_version_id,
            "path": version.binary.name,
            "contentType": version.content_type,
        })

    return result

@transaction.atomic
def delete_file_version(*, file_id, version_id, user):
    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    version = get_object_or_404(
        FileVersion,
        id=version_id,
        file=file_obj,
        is_deleted=False
    )

    # ❌ Cannot delete current version
    if file_obj.current_version_id == version.id:
        raise ValueError("Current version cannot be deleted.")

    # Soft delete version
    version.is_deleted = True
    version.save(update_fields=["is_deleted"])

    # Update file activity metadata
    file_obj.last_modified_at = timezone.now()
    file_obj.last_modified_by = user
    file_obj.save(update_fields=["last_modified_at", "last_modified_by"])

    log_event(
        actor=user,
        action="VERSION_DELETED",
        entity_type="version",
        entity_id=version.id,
        metadata={
            "file_id": str(file_obj.id),
        }
    )

    return version
