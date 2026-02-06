from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from documents.models import File, Folder

from documents.services.restore_service import (
    restore_file,
    restore_folder,
)

from documents.swaggers.restore import (
    restore_file_schema,
    restore_folder_schema
)


# class RestoreFileAPIView(APIView):
#     """
#     PATCH → Restore a deleted file
#     """

#     def patch(self, request, file_id):
#         restore_file(file_id=file_id)
#         return Response(status=status.HTTP_200_OK)

class RestoreFileAPIView(APIView):
    """
    POST → Restore a file from trash
    """
    @restore_file_schema
    def post(self, request, file_id):
        try:
            file_obj = restore_file(
                file_id=file_id,
                user=request.user if request.user.is_authenticated else None
            )
        except File.DoesNotExist:
            return Response(
                {"error": "File not found in trash"},
                status=status.HTTP_404_NOT_FOUND
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "file_id": file_obj.id,
                "status": "restored",
            },
            status=status.HTTP_200_OK
        )

# class RestoreFolderAPIView(APIView):
#     """
#     PATCH → Restore folder and entire subtree
#     """

#     def patch(self, request, folder_id):
#         restore_folder_tree(folder_id=folder_id)
#         return Response(status=status.HTTP_200_OK)
class RestoreFolderAPIView(APIView):
    """
    POST → Restore folder and entire subtree
    """
    @restore_folder_schema
    def post(self, request, folder_id):
        try:
            folder = restore_folder(
                folder_id=folder_id,
                user=request.user if request.user.is_authenticated else None
            )
        except Folder.DoesNotExist:
            return Response(
                {"error": "Folder not found in trash"},
                status=status.HTTP_404_NOT_FOUND
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "folder_id": folder.id,
                "status": "restored",
            },
            status=status.HTTP_200_OK
        )
