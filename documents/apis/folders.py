from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from documents.models import Folder


from documents.serializers import (
    FileListSerializer,
    FolderListSerializer
)


from documents.services.folder_service import (
    create_folder,
    rename_folder,
    delete_folder_cascade
)

from documents.services.folder_view_service import get_folder_view

from documents.swaggers.folders import (
    create_folder_schema,
    rename_folder_schema,
    delete_folder_schema,
    view_folder_schema
)


class CreateFolderAPIView(APIView):
    @create_folder_schema
    def post(self, request):
        name = request.data.get("name")
        parent_id = request.data.get("parent_id")
        source_id = request.data.get("source_id")

        if not name:
            return Response(
                {"error": "name is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not source_id:
            return Response(
                {"error": "source_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            folder = create_folder(
                name=name,
                source_id=source_id,
                parent_id=parent_id,
                user=request.user
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            {
                "folder_id": folder.id,
                "name": folder.name,
                "parent_id": folder.parent_id,
                "created_at": folder.created_at if folder.created_at else None
            },
            status=status.HTTP_201_CREATED
        )

class RenameFolderAPIView(APIView):
    @rename_folder_schema
    def patch(self, request, folder_id):
        new_name = request.data.get("name")

        if not new_name:
            return Response(
                {"error": "name is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:

            folder = rename_folder(
                folder_id=folder_id,
                new_name=new_name,
                user=request.user
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "folder_id": folder.id,
                "name": folder.name,
            },
            status=status.HTTP_200_OK
        )

# class DeleteFolderAPIView(APIView):
#     """
#     DELETE → Cascade soft delete folder and entire subtree
#     """

#     def delete(self, request, folder_id):
#         delete_folder_cascade(folder_id=folder_id)
#         return Response(status=status.HTTP_204_NO_CONTENT)

class DeleteFolderAPIView(APIView):
    """
    DELETE → Cascade soft delete folder and entire subtree
    """
    @delete_folder_schema
    def delete(self, request, folder_id):
        try:
            folder = delete_folder_cascade(
                folder_id=folder_id,
                user=request.user if request.user.is_authenticated else None,
            )
        except Folder.DoesNotExist:
            return Response(
                {"error": "Folder not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {
                "folder_id": folder.id,
                "status": "moved_to_trash",
            },
            status=status.HTTP_200_OK
        )

class FolderViewAPIView(APIView):
    """
    GET → List folders + files together
    """
    @view_folder_schema
    def get(self, request):
        folder_id = request.query_params.get("folder_id")

        folders, files = get_folder_view(folder_id=folder_id)

        folder_data = FolderListSerializer(folders, many=True).data
        file_data = FileListSerializer(files, many=True).data

        return Response(
            {
                "folders": folder_data,
                "files": file_data,
            },
            status=status.HTTP_200_OK
        )
