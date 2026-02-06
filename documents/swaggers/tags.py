from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status

add_tag_schema = swagger_auto_schema(
    operation_summary="Add tag to file",
    operation_description="""
    Adds a tag to a file.

    - Tags are key-only (no values)
    - Tags are case-insensitive
    - Allowed characters: letters, numbers, spaces, hyphens, underscores
    - Duplicate tags on the same file are ignored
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
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["tag"],
        properties={
            "tag": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="Tag name",
                example="invoice-2024",
            )
        },
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Tag added successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "tag": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "tag": "invoice-2024"
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Invalid tag",
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found",
        ),
    },
)


remove_tag_schema = swagger_auto_schema(
    operation_summary="Remove tag from file",
    operation_description="""
    Removes a tag from a file.

    - Only the tag relation is removed
    - File itself is not affected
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
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["tag"],
        properties={
            "tag": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="Tag name to remove",
                example="invoice-2024",
            )
        },
    ),
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="Tag removed successfully"
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File or tag not found"
        ),
    },
)

list_tags_schema = swagger_auto_schema(
    operation_summary="List file tags",
    operation_description="""
    Retrieves all tags associated with a file.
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
            description="List of tags",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "tags": openapi.Schema(
                        type=openapi.TYPE_ARRAY,
                        items=openapi.Schema(type=openapi.TYPE_STRING),
                    )
                },
            ),
            examples={
                "application/json": {
                    "tags": ["invoice", "finance", "q4_2024"]
                }
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found"
        ),
    },
)
