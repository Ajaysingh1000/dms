from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


create_meta_tag_schema = swagger_auto_schema(
    operation_summary="Create meta-tags",
    operation_description="""
    Create a meta-tag that can later be assigned to files.

    - Meta-tags define metadata fields that can later be assigned to files
    - Meta-tags must belong to exactly one source
    - Meta-tag key can contain only letters, numbers, and underscores
    - Meta-tag values are NOT assigned in this API
    """,
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["name", "source_id"],
        properties={
            "name": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="Display name of the metadata key (e.g. Invoice Number)"
            ),
            "source_id": openapi.Schema(
                type=openapi.TYPE_STRING,
                format="uuid",
                description="Source Id this meta-tag belongs to."
            ),
        },
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Meta-tag created",
            examples={
                "application/json": {
                    "id": "b2c4f5e2-4d8a-4c9e-9a9f-123456789abc",
                    "name": "Invoice Number",
                    "source_id": "f3a1d8b9-9c9b-4d21-8f5a-abcdef123456"
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Invalid input",
            examples={
                "application/json": {
                    "error": "name and source_id are required"
                }
            },
        ),
    },
)


list_meta_tags_schema = swagger_auto_schema(
    operation_summary="List meta-tags",
    operation_description="""
    Retrieve meta-tags defined for a specific source.

    - Can list meta-tags
    - Meta-tags define what metadata keys can be applied to files
    - Metadata values are NOT included
    """,
    manual_parameters=[
        openapi.Parameter(
            name="source_id",
            in_=openapi.IN_QUERY,
            type=openapi.TYPE_STRING,
            format="uuid",
            required=False,
            description="Source Id to list meta-tags for"
        )
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="List of meta-tags",
            examples={
                "application/json": [
                    {
                        "id": "b2c4f5e2-4d8a-4c9e-9a9f-123456789abc",
                        "name": "Invoice_Number",
                        "source_id": "f3a1d8b9-9c9b-4d21-8f5a-abcdef123456"
                    },
                    {
                        "id": "d7e9a4c1-6b3f-4a5c-9e1b-789012345def",
                        "name": "Vendor_Name",
                        "source_id": "null"
                    }
                ]
            },
        ),
    },
)