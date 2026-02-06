from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from documents.services.listing_service import list_root_items, list_folder_contents
from documents.utils.dev_user import get_dev_user
from documents.swaggers.listing import (
    root_listing_schema,
    view_folder_schema
)

class RootFilesAndFoldersAPIView(APIView):
    """
    GET → List root-level files and folders
    """
    @root_listing_schema
    def get(self, request):
        return Response(
            list_root_items(user=get_dev_user(), request=request),
            status=status.HTTP_200_OK
        )

class FolderContentsAPIView(APIView):
    """
    GET → List files and folders inside a folder
    """
    @view_folder_schema
    def get(self, request, folder_id):
        return Response(
            list_folder_contents(folder_id=folder_id, user=get_dev_user()),
            status=status.HTTP_200_OK
        )
