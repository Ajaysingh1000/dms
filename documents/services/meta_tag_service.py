from django.shortcuts import get_object_or_404
from django.db import IntegrityError, transaction
from django.utils import timezone

from documents.models import(
    MetaTag 
) 
from accounts.models import Source
from documents.services.audit_service import log_event


def create_meta_tag(*, name, source_id, user=None):
    source = get_object_or_404(
        Source,
        id=source_id,
    )

    tag = MetaTag(
        name=name,
        source=source,
        created_by=user if user and user.is_authenticated else None
    )

    tag.full_clean()
    tag.save()

    log_event(
        actor=user,
        action="META_TAG_CREATED",
        entity_type="meta_tag",
        entity_id=tag.id,
        metadata={
            "name": name,
            "source_id": str(source_id),
        }
    )

    return tag

def list_meta_tags(*, source_id):
    return (
        MetaTag.objects.filter(
            source_id=source_id,
        )
        .order_by("name")
    )



