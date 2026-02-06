from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status
from .common import FileListResponseSchema

mark_favorite_schema = swagger_auto_schema(
    operation_summary="Mark file as favorite",
    operation_description="""
    Marks a file as favorite for the current user.

    - Favorite is user-specific
    - File must not be deleted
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
            description="File marked as favorite",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "status": openapi.Schema(type=openapi.TYPE_STRING),
                },
                example={
                    "status": "marked_favorite"
                },
            ),
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
                example={
                    "error": "File not found"
                },
            ),
        ),
        status.HTTP_500_INTERNAL_SERVER_ERROR: openapi.Response(
            description="Internal Server Error",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
                example={
                    "error": "Something went wrong: error details here"
                },
            ),
        ),
    },
)

list_favorites_schema = swagger_auto_schema(
    operation_summary="List favorite files",
    operation_description="Returns all favorite files for the user.",
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="List of favorite files",
            schema=FileListResponseSchema,
            examples={
                "application/json": [
                    {
                        "id": "550e8400-e29b-41d4-a716-446655440000",
                        "name": "Invoice_Q4.pdf",
                        "created_at": "2024-01-01T10:00:00Z",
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

unmark_favorite_schema = swagger_auto_schema(
    operation_summary="Remove file from favorites",
    operation_description="""
Removes a file from the user's favorites.

- Favorite relationship is deleted
- File itself is not modified
""",
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format=openapi.FORMAT_UUID,
            required=True,
        ),
    ],
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="File removed from favorites"
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
                example={
                    "error": "File not found"
                },
            ),
        ),
    },
)



# unmark_favorite_schema = swagger_auto_schema(
#     operation_summary="Remove file from favorites",
#     operation_description="""
#     Removes a file from the user's favorites.

#     - Favorite relationship is deleted
#     - File itself is not modified
#     """,
#     manual_parameters=[
#         openapi.Parameter(
#             "file_id",
#             openapi.IN_PATH,
#             description="ID of the file",
#             type=openapi.TYPE_STRING,
#             format="uuid",
#             required=True,
#         ),
#     ],
#     responses={
#         status.HTTP_204_NO_CONTENT: openapi.Response(
#             description="File removed from favorites"
#         ),
#         status.HTTP_404_NOT_FOUND: openapi.Response(
#             description="File not found",
#             examples={
#                 "application/json": {
#                     "error": "File not found"
#                 }
#             },
#         ),
#     },
# )
