from drf_yasg import openapi

FileListItemSchema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        "id": openapi.Schema(
            type=openapi.TYPE_STRING,
            format=openapi.FORMAT_UUID,
        ),
        "name": openapi.Schema(type=openapi.TYPE_STRING),
        "created_at": openapi.Schema(
            type=openapi.TYPE_STRING,
            format=openapi.FORMAT_DATETIME,
        ),
        "last_modified_at": openapi.Schema(
            type=openapi.TYPE_STRING,
            format=openapi.FORMAT_DATETIME,
        ),
        "size": openapi.Schema(type=openapi.TYPE_INTEGER, description="Size of current version in bytes"),
        "current_version_id": openapi.Schema(
            type=openapi.TYPE_STRING,
            format=openapi.FORMAT_UUID,
        ),
        "is_favorite": openapi.Schema(type=openapi.TYPE_BOOLEAN),
        "tags": openapi.Schema(
            type=openapi.TYPE_ARRAY,
            items=openapi.Schema(type=openapi.TYPE_STRING),
        ),
    },
)

FileListResponseSchema = openapi.Schema(
    type=openapi.TYPE_ARRAY,
    items=FileListItemSchema,
)
