from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


source_tag_list_swagger = swagger_auto_schema(
    operation_description="**Description:** List all source tags or filter by source_id.",
    manual_parameters=[
        openapi.Parameter(
            'source_id',
            openapi.IN_QUERY,
            description="Filter tags by source ID",
            type=openapi.TYPE_INTEGER,
            required=False,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="List of source tags",
            examples={
                "application/json": [
                    {
                        "id": 1,
                        "name": "Important",
                        "background_color": "#FF5733",
                        "source": 1,
                        "created_at": "2024-01-01T10:00:00Z",
                        "updated_at": "2024-01-01T10:00:00Z"
                    }
                ]
            }
        ),
    }
)

source_tag_create_swagger = swagger_auto_schema(
    operation_description="**Description:** Create source tag(s). Can create for single or multiple sources with same name and color.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Tag name'),
            'background_color': openapi.Schema(type=openapi.TYPE_STRING, description='Hex color code', default='#3B4A6B'),
            'source': openapi.Schema(type=openapi.TYPE_INTEGER, description='Single source ID or array of source IDs'),
        },
        required=['name', 'source']
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Tag(s) created successfully",
            examples={
                "application/json": [
                    {
                        "id": 1,
                        "name": "Important",
                        "background_color": "#FF5733",
                        "source": 1,
                        "created_at": "2024-01-01T10:00:00Z",
                        "updated_at": "2024-01-01T10:00:00Z"
                    }
                ]
            }
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Validation errors",
            examples={
                "application/json": {
                    "errorCode": "VALIDATION_ERROR",
                    "errorMessage": {"name": ["This field is required."]}
                }
            }
        ),
    }
)

source_tag_detail_swagger = swagger_auto_schema(
    operation_description="**Description:** Retrieve a specific source tag.",
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Source tag details",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Important",
                    "background_color": "#FF5733",
                    "source": 1,
                    "created_at": "2024-01-01T10:00:00Z",
                    "updated_at": "2024-01-01T10:00:00Z"
                }
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Tag not found",
            examples={
                "application/json": {
                    "errorCode": "NOT_FOUND",
                    "errorMessage": "Tag not found"
                }
            }
        ),
    }
)

source_tag_update_swagger = swagger_auto_schema(
    operation_description="**Description:** Update a source tag.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Tag name'),
            'background_color': openapi.Schema(type=openapi.TYPE_STRING, description='Hex color code'),
        }
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Tag updated successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Updated Tag",
                    "background_color": "#00FF00",
                    "source": 1,
                    "created_at": "2024-01-01T10:00:00Z",
                    "updated_at": "2024-01-01T11:00:00Z"
                }
            }
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Validation errors",
            examples={
                "application/json": {
                    "errorCode": "VALIDATION_ERROR",
                    "errorMessage": {"name": ["This field may not be blank."]}
                }
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Tag not found",
            examples={
                "application/json": {
                    "errorCode": "NOT_FOUND",
                    "errorMessage": "Tag not found"
                }
            }
        ),
    }
)

source_tag_delete_swagger = swagger_auto_schema(
    operation_description="**Description:** Delete a source tag.",
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="Tag deleted successfully",
            examples={
                "application/json": {"message": "Tag deleted successfully"}
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Tag not found",
            examples={
                "application/json": {
                    "errorCode": "NOT_FOUND",
                    "errorMessage": "Tag not found"
                }
            }
        ),
    }
)
