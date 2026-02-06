from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


restore_file_schema = swagger_auto_schema(
    operation_summary="Restore file from trash",
    operation_description="""
    Restores a file from trash.

    - Restores all versions
    - File returns to its original folder
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="File restored successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "file_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "restored": openapi.Schema(type=openapi.TYPE_BOOLEAN),
                },
            ),
            examples={
                "application/json": {
                    "file_id": "uuid",
                    "restored": True
                }
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found in trash",
        ),
    },
)

restore_folder_schema = swagger_auto_schema(
    operation_summary="Restore folder from trash",
    operation_description="""
    Restores a folder from trash.

    - Restores entire folder tree
    - Restores all files and versions inside
    """,
    manual_parameters=[
        openapi.Parameter(
            "folder_id",
            openapi.IN_PATH,
            description="ID of the folder",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Folder restored successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "folder_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "restored": openapi.Schema(type=openapi.TYPE_BOOLEAN),
                },
            ),
            examples={
                "application/json": {
                    "folder_id": "uuid",
                    "restored": True
                }
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Folder not found in trash",
        ),
    },
)
