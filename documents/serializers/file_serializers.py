from rest_framework import serializers
from documents.models import File, Folder


class UploadFileSerializer(serializers.Serializer):
    file = serializers.FileField()
    name = serializers.CharField(max_length=255, required=False)
    folder_id = serializers.UUIDField(required=False)
    source_id = serializers.IntegerField(required=False)


class FileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = [
            "id",
            "name",
            "size",
            "content_type",
            "uploaded_at",
            "folder",
        ]