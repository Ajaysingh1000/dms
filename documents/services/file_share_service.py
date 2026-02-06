from django.shortcuts import get_object_or_404
from django.db import transaction
from django.utils import timezone
from django.http import FileResponse
import mimetypes

from documents.models import File, FileShare
from documents.utils.share_expiry import SHARE_EXPIRY_MAP
from documents.services.audit_service import log_event
from documents.services.async_email import enqueue_send_share_email
from django.conf import settings



@transaction.atomic
def share_file_bulk(*, file_id, emails, expiry_key, user):
    if expiry_key not in SHARE_EXPIRY_MAP:
        raise ValueError("Invalid expiry option")

    if not emails or not isinstance(emails, list):
        raise ValueError("Emails must be a non-empty list")

    file_obj = get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    delta = SHARE_EXPIRY_MAP[expiry_key]
    expires_at = None if delta is None else timezone.now() + delta

    shares = []

    for email in emails:
        share = FileShare.objects.create(
            file=file_obj,
            email=email,
            expires_at=expires_at,
            created_by=user if user and user.is_authenticated else None,
        )
        shares.append(share)

        share_link = f"{settings.FRONTEND_URL}/documents/shared/{share.token}"

        enqueue_send_share_email(
            to_email=email,
            file_name=file_obj.name,
            share_link=share_link,
            expires_at=expires_at
        )
        

        log_event(
            actor=user,
            action="FILE_SHARED",
            entity_type="file",
            entity_id=file_obj.id,
            metadata={
                "email": email,
                "expires_at": expires_at.isoformat() if expires_at else "never"
            }
        )

    return file_obj, shares


def get_shared_file_response(*, token):
    """
    Validates shared link token and returns FileResponse.
    """

    share = get_object_or_404(
        FileShare,
        token=token
    )

    if not share.is_active():
        raise PermissionError("Share link expired or revoked")

    file_obj = share.file

    # Current version is authoritative
    version = file_obj.current_version
    if not version:
        raise PermissionError("No active version available")

    binary_file = version.binary

    content_type = (
        version.content_type
        or mimetypes.guess_type(binary_file.name)[0]
        or "application/octet-stream"
    )

    response = FileResponse(
        binary_file.open("rb"),
        content_type=content_type
    )

    # 🔑 Inline display (browser preview)
    response["Content-Disposition"] = (
        f'inline; filename="{file_obj.name}"'
    )

    return response


@transaction.atomic
def revoke_file_share(*, file_id, share_id, user):
    share = get_object_or_404(
        FileShare,
        id=share_id,
        file_id=file_id,
        is_revoked=False,
    )

    share.is_revoked = True
    share.save(update_fields=["is_revoked"])

    log_event(
        actor=user,
        action="FILE_SHARE_REVOKED",
        entity_type="file",
        entity_id=file_id,
        metadata={
            "share_id": str(share.id),
            "email": share.email,
        },
    )

    return share
