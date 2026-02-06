from django.shortcuts import get_object_or_404
from documents.models import File, FileTag

def add_tag(*, file_id, tag):
    file_obj=get_object_or_404(
        File,
        id=file_id,
        is_deleted=False
    )

    tag = tag.lower().strip()

    FileTag.objects.get_or_create(
        file = file_obj,
        name = tag
    )

def remove_tag(*, file_id, tag):
    FileTag.objects.filter(
        file_id=file_id,
        name=tag.lower().strip()   
    ).delete()


def list_file_tags(*, file_id):
    return list(
        FileTag.objects.filter(file_id=file_id).values_list("name", flat=True)
    )