from documents.models import File, FileTag
from documents.services.favorite_service import annotate_is_favorite
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404
from documents.models import(
    MetaTag
)

def search_files(*, user, query):
    """
    Global file search by file name only.
    Searches across all folders.
    """

    qs = ( File.objects.filter(
        is_deleted=False,
        name__icontains=query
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

    qs = annotate_is_favorite(qs, user)

    return qs


def search_files_by_meta_tag(*, user, meta_key, meta_value):
    """
    Search files by meta-tag key and value.
    """

    meta_tag = get_object_or_404(
        MetaTag,
        name=meta_key,
    )

    qs = (
        File.objects
        .filter(
            is_deleted=False,
            meta_tag_values__meta_tag=meta_tag,
            meta_tag_values__value=meta_value,
        )
        .select_related("current_version")
        .prefetch_related(
            Prefetch(
                "tags",
                queryset=FileTag.objects.only("name")
            )
        )
        .order_by("-last_modified_at")
        .distinct()
    )

    qs = annotate_is_favorite(qs, user)

    return qs