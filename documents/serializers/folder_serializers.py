from rest_framework import serializers
from documents.models import File, Folder

class FolderListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Folder
        fields = [
            "id",
            "name",
            "created_at",
            "parent",
        ]