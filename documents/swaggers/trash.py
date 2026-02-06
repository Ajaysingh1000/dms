from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status
from documents.swaggers.common import FileListResponseSchema

list_trash_schema = swagger_auto_schema(
    operation_summary="List trash items",
    operation_description="""
    Returns items currently in trash.

    - Includes only top-level deleted files and folders
    - Nested deleted items are hidden
    """,
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Trash items",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "files": FileListResponseSchema,
                    "folders": openapi.Schema(
                        type=openapi.TYPE_ARRAY,
                        items=openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                "id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                                "name": openapi.Schema(type=openapi.TYPE_STRING),
                                "created_at": openapi.Schema(
                                    type=openapi.TYPE_STRING, format="date-time"
                                ),
                            },
                        ),
                    ),
                },
            ),
            examples={
                "application/json": {
                    "files": [
                        {
                            "id": "uuid",
                            "name": "Old_Report.pdf",
                            "created_at": "2025-01-12T09:00:00Z",
                            "last_modified_at": "2025-01-10T09:00:00Z",
                            "size": 1024,
                            "current_version_id": "9f1c2d4e-1b8a-4d2e-9f2e-123456789abc",
                            "is_favorite": False,
                            "tags": ["invoice", "q4"]
                        }
                    ],
                    "folders": [
                        {
                            "id": "uuid",
                            "name": "Archived",
                            "created_at": "2024-12-01T10:00:00Z"
                        }
                    ]
                }
            },
        ),
    },
)

purge_file_schema = swagger_auto_schema(
    operation_summary="Permanently delete file",
    operation_description="""
    Permanently deletes a file from trash.

    - File must already be in trash
    - This action cannot be undone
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
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="File permanently deleted"
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found in trash"
        ),
    },
)

purge_folder_schema = swagger_auto_schema(
    operation_summary="Permanently delete folder",
    operation_description="""
    Permanently deletes a folder from trash.

    - Deletes entire folder tree
    - Deletes all files and versions
    - This action cannot be undone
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
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="Folder permanently deleted"
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Folder not found in trash"
        ),
    },
)
