from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from documents.models import File, Folder

from documents.services.permanent_delete_service import (
    purge_file,
    purge_folder
)

from documents.services.trash_service import (
    # list_trash_folders,
    # list_trash_files,
    list_trash_items
)

# from documents.serializers import (
#     FileListSerializer,
#     FolderListSerializer,
# )
from documents.swaggers.trash import (
    list_trash_schema,
    purge_file_schema,
    purge_folder_schema
)

class TrashListAPIView(APIView):
    """
    GET → List files and folders in trash
    """
    @list_trash_schema
    def get(self, request):
        return Response(
            list_trash_items(),
            status=status.HTTP_200_OK
        )


# class TrashListAPIView(APIView):
#     """
#     GET → List trash folders and files
#     """

#     def get(self, request):
#         folders = list_trash_folders()
#         files = list_trash_files()

#         return Response(
#             {
#                 "folders": FolderListSerializer(folders, many=True).data,
#                 "files": FileListSerializer(files, many=True).data,
#             },
#             status=status.HTTP_200_OK
#         )

# class PermanentDeleteFileAPIView(APIView):
#     """
#     DELETE → Permanently delete file from trash
#     """

#     def delete(self, request, file_id):
#         permanently_delete_file(file_id=file_id)
#         return Response(status=status.HTTP_204_NO_CONTENT)

class PurgeFileAPIView(APIView):
    """
    DELETE → Permanently delete file from trash
    """
    @purge_file_schema
    def delete(self, request, file_id):
        try:
            purge_file(file_id=file_id, user=request.user)
        except File.DoesNotExist:
            return Response(
                {"error": "File not found in trash"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(status=status.HTTP_204_NO_CONTENT)


# class PermanentDeleteFolderAPIView(APIView):
#     """
#     DELETE → Permanently delete folder tree from trash
#     """

#     def delete(self, request, folder_id):
#         permanently_delete_folder_tree(folder_id=folder_id)
#         return Response(status=status.HTTP_204_NO_CONTENT)


class PurgeFolderAPIView(APIView):
    """
    DELETE → Permanently delete folder and entire subtree
    """
    @purge_folder_schema
    def delete(self, request, folder_id):
        try:
            purge_folder(folder_id=folder_id, user=request.user)
        except Folder.DoesNotExist:
            return Response(
                {"error": "Folder not found in trash"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(status=status.HTTP_204_NO_CONTENT)
