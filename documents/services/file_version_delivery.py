from django.http import FileResponse
from django.shortcuts import get_object_or_404

from documents.models import File, FileVersion


def _get_version_or_404(*, file_id, version_id):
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

    return file_obj, version

def deliver_version(*, file_id, version_id, disposition: str):
    """
    disposition: 'inline' (view) or 'attachment' (download)
    """
    _, version = _get_version_or_404(
        file_id=file_id,
        version_id=version_id
    )

    response = FileResponse(
        version.binary.open("rb"),
        content_type=version.content_type,
    )

    filename = version.binary.name.split("/")[-1]

    response["Content-Disposition"] = (
        f'{disposition}; filename="{filename}"'
    )

    response["Content-Length"] = version.size

    return response
