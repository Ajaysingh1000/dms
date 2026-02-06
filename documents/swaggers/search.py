from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from documents.swaggers.common import FileListResponseSchema

file_search_schema = swagger_auto_schema(
    operation_summary="Global file search",
    operation_description="""
Search files globally by file name.

- Case-insensitive
- Searches across all folders
- Deleted files are excluded
""",
    manual_parameters=[
        openapi.Parameter(
            "search",
            openapi.IN_QUERY,
            description="Search term (file name)",
            type=openapi.TYPE_STRING,
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Search results",
            schema=FileListResponseSchema,
            examples={
                "application/json": [
                    {
                        "id": "550e8400-e29b-41d4-a716-446655440000",
                        "name": "Invoice_Q4.pdf",
                        "created_at": "2025-01-12T09:00:00Z",
                        "last_modified_at": "2025-01-12T09:00:00Z",
                        "size": 1024,
                        "current_version_id": "9f1c2d4e-1b8a-4d2e-9f2e-123456789abc",
                        "is_favorite": False,
                        "tags": ["invoice", "q4"],
                    }
                ]
            },
        ),
    },
)

meta_tag_search_schema = swagger_auto_schema(
    operation_summary="Search files by meta-tag",
    operation_description="""
    Search files using meta-tag key and value.
    """,
    manual_parameters=[
        openapi.Parameter(
            "meta_key",
            openapi.IN_QUERY,
            type=openapi.TYPE_STRING,
            required=True,
            description="Meta-tag key"
        ),
        openapi.Parameter(
            "meta_value",
            openapi.IN_QUERY,
            type=openapi.TYPE_STRING,
            required=True,
            description="Meta-tag value"
        ),
    ],
    responses={
        200: openapi.Response(
            description="Matching files",
            examples={
                "application/json": [
                    {
                        "id": "550e8400-e29b-41d4-a716-446655440000",
                        "name": "Invoice_Q4.pdf",
                        "created_at": "2025-01-12T09:00:00Z",
                        "last_modified_at": "2025-01-12T09:00:00Z",
                        "size": 1024,
                        "current_version_id": "9f1c2d4e-1b8a-4d2e-9f2e-123456789abc",
                        "is_favorite": False,
                        "tags": ["invoice", "q4"],
                    }
                ]
            }
        )
    }
)
