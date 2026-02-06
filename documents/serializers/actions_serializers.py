from rest_framework import serializers
from documents.models import File, Folder

class RenameFileSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)


class MoveFileSerializer(serializers.Serializer):
    """
    target_folder_id:
      - UUID → move into folder
      - null → move to root
    """
    target_folder_id = serializers.UUIDField(required=False, allow_null=True)

class UploadNewVersionSerializer(serializers.Serializer):
    file = serializers.FileField()
