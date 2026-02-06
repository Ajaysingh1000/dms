from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status
from documents.swaggers.common import FileListResponseSchema

root_listing_schema = swagger_auto_schema(
    operation_summary="List root contents",
    operation_description="""
    Retrieves contents at the root level.

    - Lists top-level folders
    - Lists files that are not inside any folder
    - Deleted items are excluded
    """,
    manual_parameters=[
        openapi.Parameter(
            "source_id",
            openapi.IN_QUERY,
            type=openapi.TYPE_INTEGER,
            format="int",
            required=True,
            description="Source ID"
        )
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Root contents",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "folders": openapi.Schema(
                        type=openapi.TYPE_ARRAY,
                        items=openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                "id": openapi.Schema(
                                    type=openapi.TYPE_STRING, format="uuid"
                                ),
                                "name": openapi.Schema(type=openapi.TYPE_STRING),
                                "created_at": openapi.Schema(
                                    type=openapi.TYPE_STRING, format="date-time"
                                ),
                            },
                        ),
                    ),
                    "files": FileListResponseSchema
                },
            ),
            examples={
                "application/json": {
                    "folders": [
                        {
                            "id": "uuid",
                            "name": "Invoices",
                            "created_at": "2024-01-01T10:00:00Z"
                        }
                    ],
                    "files": [
                        {
                            "id": "uuid",
                            "name": "Company_Policy.pdf",
                            "created_at": "2024-01-01T10:00:00Z",
                            "last_modified_at": "2025-01-12T09:30:00Z",
                            "size": 1024,
                            "current_version_id": "uuid",
                            "is_favorite": False,
                            "tags": ["policy", "hr"]
                        }
                    ]
                }
            },
        ),
    },
)

view_folder_schema = swagger_auto_schema(
    operation_summary="View folder contents",
    operation_description="""
    Retrieves contents of a folder.

    - Lists direct child folders
    - Lists files inside the folder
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
            description="Folder contents",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "folder": openapi.Schema(
                        type=openapi.TYPE_OBJECT,
                        properties={
                            "id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                            "name": openapi.Schema(type=openapi.TYPE_STRING),
                        },
                    ),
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
                    "files": FileListResponseSchema
                },
            ),
            examples={
                "application/json": {
                    "folder": {
                        "id": "uuid",
                        "name": "Invoices"
                    },
                    "folders": [
                        {
                            "id": "uuid",
                            "name": "2024",
                            "created_at": "2024-01-01T10:00:00Z"
                        }
                    ],
                    "files": [
                        {
                            "id": "uuid",
                            "name": "Invoice_Jan.pdf",
                            "created_at": "2024-01-01T10:00:00Z",
                            "last_modified_at": "2025-01-10T09:00:00Z",
                            "size": 1024,
                            "current_version_id": "uuid",
                            "is_favorite": True,
                            "tags": ["invoice", "finance"]
                        }
                    ]
                }
            },
        ),
    },
)
