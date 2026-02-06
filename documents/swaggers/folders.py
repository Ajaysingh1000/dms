from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status

create_folder_schema = swagger_auto_schema(
    operation_summary="Create folder",
    operation_description="""
    Creates a new folder.

    - Can be created at root or inside another folder
    - Folder names must be unique within the same parent
    - Case-sensitive (Documents ≠ documents)
    """,
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["name"],
        properties={
            "name": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="Folder name",
            ),
            "parent_id": openapi.Schema(
                type=openapi.TYPE_STRING,
                format="uuid",
                nullable=True,
                description="Parent folder ID (null for root)",
            ),
            "source_id": openapi.Schema(
                type=openapi.TYPE_INTEGER,
                format="int",
                description="Source ID",
            ),
        },
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Folder created successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "folder_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "name": openapi.Schema(type=openapi.TYPE_STRING),
                    "parent_id": openapi.Schema(
                        type=openapi.TYPE_STRING, format="uuid", nullable=True
                    ),
                    "created_at": openapi.Schema(
                        type=openapi.TYPE_STRING, format="date-time"
                    ),
                },
            ),
            examples={
                "application/json": {
                    "folder_id": "uuid",
                    "name": "Invoices",
                    "parent_id": None,
                    "created_at": "2025-01-15T09:00:00Z",
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Bad request",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "error": "Folder name is required",
                }
            },
        ),
        status.HTTP_409_CONFLICT: openapi.Response(
            description="Conflict",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "error": "The folder name already exists in the selected location.",
                }
            },
        ),
    },
)


rename_folder_schema = swagger_auto_schema(
    operation_summary="Rename folder",
    operation_description="""
    Renames an existing folder.

    -Folder name must be unique within the same parent
    -Case-sensitive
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
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["name"],
        properties={
            "name": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="New folder name",
            )
        },
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Folder renamed successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "folder_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "name": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "folder_id": "uuid",
                    "name": "Archived Invoices",
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Bad request",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "error": "Folder name is required",
                }
            },
        ),
        status.HTTP_409_CONFLICT: openapi.Response(
            description="Conflict",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "error": "The folder name already exists in the selected location.",
                }
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Folder not found"
        ),
    },
)

delete_folder_schema = swagger_auto_schema(
    operation_summary="Delete folder (move to trash)",
    operation_description="""
    Soft deletes a folder.

    - Entire folder tree is moved to trash
    - Files and versions are also soft deleted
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
            description="Folder moved to trash"
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Folder not found"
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
                    "files": openapi.Schema(
                        type=openapi.TYPE_ARRAY,
                        items=openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                "id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                                "name": openapi.Schema(type=openapi.TYPE_STRING),
                                "last_modified_at": openapi.Schema(
                                    type=openapi.TYPE_STRING, format="date-time"
                                ),
                                "current_version_id": openapi.Schema(
                                    type=openapi.TYPE_STRING, format="uuid", nullable=True
                                ),
                                "is_favorite": openapi.Schema(type=openapi.TYPE_BOOLEAN),
                                "tags": openapi.Schema(
                                    type=openapi.TYPE_ARRAY,
                                    items=openapi.Schema(type=openapi.TYPE_STRING),
                                ),
                            },
                        ),
                    ),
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
                            "last_modified_at": "2025-01-10T09:00:00Z",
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
