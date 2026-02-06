from django.http import FileResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from documents.models import File, Folder
from documents.serializers import UploadFileSerializer
import mimetypes
from documents.services.file_service import DuplicateFileError

from documents.serializers import (
    MoveFileSerializer,
    RenameFileSerializer,
    UploadNewVersionSerializer
)

from documents.services.file_service import DuplicateFileNameError

from documents.services.file_service import (
    create_file,
    get_file,
    delete_file,
    move_file,
    rename_file,
    add_meta_tag_value,
    update_meta_tag_value,
    delete_meta_tag_value,
    list_file_meta_tags,
)

from documents.services.file_version_service import (
    upload_new_version,
    set_current_version,
    list_file_versions,
    delete_file_version
    
)

from documents.services.file_version_delivery import deliver_version

from documents.swaggers.files import (
    upload_file_schema,
    move_file_schema,
    rename_file_schema,
    delete_file_schema,
    upload_new_version_schema,
    set_current_version_schema,
    list_file_versions_schema,
    delete_file_version_schema,
    view_file_schema,
    download_file_schema,
    view_file_version_schema,
    download_file_version_schema,
    add_file_meta_tag_schema,
    update_file_meta_tag_schema,
    delete_file_meta_tag_schema,
    list_file_meta_tags_schema,
)

class UploadFileAPIView(APIView):
    """
    POST → Create a new file (v1 is auto current)
    """
    @upload_file_schema
    def post(self, request):
        serializer = UploadFileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:

        # 1️⃣ Create File
            file_obj, version = create_file(
                name=serializer.validated_data.get("name", None),
                source_id=serializer.validated_data.get("source_id"),
                uploaded_file=serializer.validated_data["file"],
                folder_id=serializer.validated_data.get("folder_id"),
                user=request.user if request.user.is_authenticated else None,
            )
        except DuplicateFileError as e:
            return Response(
                {
                    "error": "The file name already exists in the selected folder.",
                    "existing_sfile_id": e.file.id,
                    "action":"UPLOAD_AS_VERSION"
                },
                status=status.HTTP_409_CONFLICT
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        return Response(
            {
                "file_id": file_obj.id,
                "version_id": version.id,
                "version_number": version.version_number,
                "current_version": True,
                "name": file_obj.name,
                "created_at": file_obj.created_at,
            },
            status=status.HTTP_201_CREATED
        )


# class UploadFileAPIView(APIView):

#     def post(self, request):
#         print("FILES:", request.FILES)
#         print("DATA:", request.data)

#         if "file" not in request.FILES:
#             return Response(
#                 {"error": "file is required"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )
        
#         name = request.data.get("name", request.FILES["file"].name)
#         folder_id = request.data.get("folder_id")

#         file_obj = upload_file(
#             name=name,
#             uploaded_file=request.FILES["file"],
#             folder_id=folder_id,
#             user=request.user
#         )

#         return Response(
#             {
#                 "file_id": file_obj.id,
#                 "folder_id": file_obj.folder.id if file_obj.folder else None
             
#              },

#             status=status.HTTP_201_CREATED
#         )

class ViewFileAPIView(APIView):

    @view_file_schema
    def get(self, request, file_id):
        file_obj = get_file(file_id=file_id)

        version = file_obj.current_version
        binary_file = version.binary
        content_type = (
            version.content_type
            or mimetypes.guess_type(binary_file.name)[0]
            or "application/octet-stream"
        )

        response = FileResponse(
            binary_file.open('rb'),
            content_type=content_type
        )
        response["Content-Disposition"] = (
            f'inline; filename="{file_obj.name.split("/")[-1]}"'
        )
        return response

class DownloadFileAPIView(APIView):

    @download_file_schema
    def get(self, request, file_id):
        file_obj = get_file(file_id=file_id)
        version = file_obj.current_version
        binary_file = version.binary

        content_type = (
            version.content_type
            or mimetypes.guess_type(binary_file.name)[0]
            or "application/octet-stream"
        )

        response = FileResponse(
            binary_file.open("rb"),
            content_type=content_type,
            as_attachment=True,
            filename=file_obj.name,
        )

        return response

# class DeleteFileAPIView(APIView):

#     def delete(self, request, file_id):
#         delete_file(file_id=file_id)
#         return Response(status=status.HTTP_204_NO_CONTENT)


class DeleteFileAPIView(APIView):
    """
    DELETE → Move file (and all versions) to trash
    """
    @delete_file_schema
    def delete(self, request, file_id):
        try:
            file_obj = delete_file(
                file_id=file_id,
                user=request.user
            )
        except File.DoesNotExist:
            return Response(
                {"error": "File not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {
                "file_id": file_obj.id,
                "status": "moved_to_trash",
            },
            status=status.HTTP_200_OK
        )


class MoveFileAPIView(APIView):
    """
    PATCH → Move file between folders or to root
    """
    @move_file_schema
    def patch(self, request, file_id):
        serializer = MoveFileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        target_folder_id = serializer.validated_data.get("target_folder_id")

        file_obj = move_file(
            file_id=file_id,
            target_folder_id=target_folder_id
        )

        return Response(
            {
                "file_id": file_obj.id,
                "folder_id": file_obj.folder.id if file_obj.folder else None
            },
            status=status.HTTP_200_OK
        )

class RenameFileAPIView(APIView):
    """
    PATCH → Rename file
    """
    @rename_file_schema
    def patch(self, request, file_id):
        new_name = request.data.get("name")

        if not new_name:
            return Response(
                {"error": "name is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:

            file_obj = rename_file(
                file_id=file_id,
                new_name=new_name,
                user=request.user if request.user.is_authenticated else None
            )
        except DuplicateFileNameError as e:
            return Response(
                {"error":str(e)},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            {
                "file_id": file_obj.id,
                "name": file_obj.name
            },
            status=status.HTTP_200_OK
        )

# class UploadNewVersionAPIView(APIView):
#     """
#     POST → Upload a new version (does NOT set it as current)
#     """

#     def post(self, request, file_id):
#         serializer = UploadNewVersionSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         try:
#             version = upload_new_version(
#                 file_id=file_id,
#                 uploaded_file=serializer.validated_data["file"],
#                 user=request.user,
#             )
#         except ValueError as e:
#             return Response(
#                 {"error": str(e)},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         return Response(
#             {
#                 "file_id": file_id,
#                 "version_id": version.id,
#                 "version_number": version.version_number,
#                 "uploaded_at": version.uploaded_at,
#             },
#             status=status.HTTP_201_CREATED
#         )

class UploadNewVersionAPIView(APIView):
    """
    POST → Upload a new version for an existing file
    """
    @upload_new_version_schema
    def post(self, request, file_id):
        serializer = UploadNewVersionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            version = upload_new_version(
                file_obj=File.objects.get(id=file_id, is_deleted=False),
                uploaded_file=serializer.validated_data["file"],
                user=request.user if request.user.is_authenticated else None,
                set_as_current=False,   # 🔒 important
            )
        except File.DoesNotExist:
            return Response(
                {"error": "File not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "file_id": file_id,
                "version_id": version.id,
                "version_number": version.version_number,
                "uploaded_at": version.uploaded_at,
            },
            status=status.HTTP_201_CREATED
        )


class SetCurrentVersionAPIView(APIView):
    """
    POST → Set a file version as current
    """
    @set_current_version_schema
    def post(self, request, file_id, version_id):
        try:
            file_obj = set_current_version(
                file_id=file_id,
                version_id=version_id,
                user=request.user if request.user.is_authenticated else None,
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "file_id": file_obj.id,
                "current_version_id": file_obj.current_version.id,
                "last_modified_at": file_obj.last_modified_at,
            },
            status=status.HTTP_200_OK
        )

class ListFileVersionsAPIView(APIView):
    """
    GET → List all versions of a file
    """
    @list_file_versions_schema
    def get(self, request, file_id):
        versions = list_file_versions(file_id=file_id)

        return Response(
            versions,
            status=status.HTTP_200_OK
        )

class ViewFileVersionAPIView(APIView):
    """
    GET → View a specific file version (inline)
    """
    @view_file_version_schema
    def get(self, request, file_id, version_id):
        return deliver_version(
            file_id=file_id,
            version_id=version_id,
            disposition="inline",
        )


class DownloadFileVersionAPIView(APIView):
    """
    GET → Download a specific file version
    """
    @download_file_version_schema
    def get(self, request, file_id, version_id):
        return deliver_version(
            file_id=file_id,
            version_id=version_id,
            disposition="attachment",
        )

class DeleteFileVersionAPIView(APIView):
    """
    DELETE → Delete a non-current file version
    """
    @delete_file_version_schema
    def delete(self, request, file_id, version_id):
        try:
            version = delete_file_version(
                file_id=file_id,
                version_id=version_id,
                user=request.user,
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "file_id": file_id,
                "deleted_version_id": version.id,
            },
            status=status.HTTP_200_OK
        )

class AddFileMetaTagValueAPIView(APIView):
    """
    POST → Add meta-tag value to a file
    """
    @add_file_meta_tag_schema
    def post(self, request, file_id):
        meta_tag_id = request.data.get("meta_tag_id")
        value = request.data.get("value")

        if not meta_tag_id or not value:
            return Response(
                {"error": "meta_tag_id and value are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            meta_value = add_meta_tag_value(
                file_id=file_id,
                meta_tag_id=meta_tag_id,
                value=value,
                user=request.user,
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        

        return Response(
            {
                "id": meta_value.id,
                "file_id": meta_value.file_id,
                "meta_tag": {
                    "id": meta_value.meta_tag_id,
                    "name": meta_value.meta_tag.name,
                },
                "value": meta_value.value,
                "created_at": meta_value.created_at,
            },
            status=status.HTTP_201_CREATED
        )

class UpdateFileMetaTagValueAPIView(APIView):
    """
    PATCH → Update meta-tag value on a file
    """
    @update_file_meta_tag_schema
    def patch(self, request, file_id, meta_tag_id):
        value = request.data.get("value")

        if not value:
            return Response(
                {"error": "value is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            meta_value = update_meta_tag_value(
                file_id=file_id,
                meta_tag_id=meta_tag_id,
                value=value,
                user=request.user,
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "id": meta_value.id,
                "file_id": meta_value.file_id,
                "meta_tag": {
                    "id": meta_value.meta_tag_id,
                    "name": meta_value.meta_tag.name,
                },
                "value": meta_value.value,
                "updated_at": meta_value.updated_at,
            },
            status=status.HTTP_200_OK
        )


class DeleteFileMetaTagValueAPIView(APIView):
    """
    DELETE → Remove meta-tag from a file
    """
    @delete_file_meta_tag_schema
    def delete(self, request, file_id, meta_tag_id):
        try:
            delete_meta_tag_value(
                file_id=file_id,
                meta_tag_id=meta_tag_id,
                user=request.user,
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(status=status.HTTP_204_NO_CONTENT)


class ListFileMetaTagsAPIView(APIView):
    """
    GET → List meta-tags and values for a file
    """
    @list_file_meta_tags_schema
    def get(self, request, file_id):
        meta_values = list_file_meta_tags(file_id=file_id)

        return Response(
            [
                {
                    "meta_tag": {
                        "id": mv.meta_tag.id,
                        "name": mv.meta_tag.name,
                    },
                    "value": mv.value,
                    "created_at": mv.created_at,
                    "updated_at": mv.updated_at,
                }
                for mv in meta_values
            ],
            status=status.HTTP_200_OK
        )
