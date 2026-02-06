from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


# Source List/Create API
source_list_create_swagger = swagger_auto_schema(
    operation_description="**Description:** List all sources user has access to or create a new source.",
    manual_parameters=[
        openapi.Parameter(
            'search',
            openapi.IN_QUERY,
            description="Search sources by name (case-insensitive)",
            type=openapi.TYPE_STRING,
            required=False,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="List of sources",
            examples={
                "application/json": [
                    {
                        "id": 1,
                        "name": "Project Documents",
                        "description": "Main project documentation source",
                        "default_access": True,
                        "doc_summary": "on_demand",
                        "created_at": "2024-01-01T10:00:00Z",
                        "created_by": {
                            "id": 1,
                            "username": "admin",
                            "email": "admin@example.com",
                            "first_name": "Admin",
                            "last_name": "User"
                        },
                        "members": [
                            {
                                "id": 1,
                                "user": {
                                    "id": 1,
                                    "username": "user1",
                                    "email": "user1@example.com",
                                    "first_name": "John",
                                    "last_name": "Doe"
                                },
                                "group": None,
                                "permission": "source_admin",
                                "confirmation_status": "confirmed",
                                "status": True,
                                "added_at": "2024-01-01T10:00:00Z"
                            }
                        ]
                    }
                ]
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        )
    }
)

source_create_swagger = swagger_auto_schema(
    operation_description="**Description:** Create a new source. Creator gets source_admin permission automatically.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Source name'),
            'description': openapi.Schema(type=openapi.TYPE_STRING, description='Source description'),
            'default_access': openapi.Schema(type=openapi.TYPE_BOOLEAN, description='Default access setting'),
            'doc_summary': openapi.Schema(
                type=openapi.TYPE_STRING,
                enum=['on_demand', 'disable'],
                description='Document summary setting'
            ),
        },
        required=['name', 'description']
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Source created successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Project Documents",
                    "description": "Main project documentation source",
                    "default_access": True,
                    "doc_summary": "on_demand",
                    "created_at": "2024-01-01T10:00:00Z",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "members": []
                }
            }
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Validation errors",
            examples={
                "application/json": {"name": ["This field is required."]}
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        )
    }
)

# Source Detail API
source_detail_swagger = swagger_auto_schema(
    operation_description="**Description:** Retrieve, update or delete a specific source. Requires appropriate permissions.",
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Source details",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Project Documents",
                    "description": "Main project documentation source",
                    "default_access": True,
                    "doc_summary": "on_demand",
                    "created_at": "2024-01-01T10:00:00Z",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "members": [
                        {
                            "id": 1,
                            "user": {
                                "id": 1,
                                "username": "user1",
                                "email": "user1@example.com",
                                "first_name": "John",
                                "last_name": "Doe"
                            },
                            "group": None,
                            "permission": "source_admin",
                            "confirmation_status": "confirmed",
                            "status": True,
                            "added_at": "2024-01-01T10:00:00Z"
                        }
                    ]
                }
            }
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Permission denied",
            examples={
                "application/json": {"detail": "You do not have permission to perform this action."}
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Source not found",
            examples={
                "application/json": {"detail": "Not found."}
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        )
    }
)

source_update_swagger = swagger_auto_schema(
    operation_description="**Description:** Update source details. Requires read_write, full_access, or source_admin permission.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Source name'),
            'description': openapi.Schema(type=openapi.TYPE_STRING, description='Source description'),
            'default_access': openapi.Schema(type=openapi.TYPE_BOOLEAN, description='Default access setting'),
            'doc_summary': openapi.Schema(
                type=openapi.TYPE_STRING,
                enum=['on_demand', 'disable'],
                description='Document summary setting'
            ),
        }
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Source updated successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Updated Project Documents",
                    "description": "Updated project documentation source",
                    "default_access": False,
                    "doc_summary": "disable",
                    "created_at": "2024-01-01T10:00:00Z",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "members": []
                }
            }
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Validation errors",
            examples={
                "application/json": {"name": ["This field may not be blank."]}
            }
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Permission denied",
            examples={
                "application/json": {"detail": "You do not have permission to perform this action."}
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Source not found",
            examples={
                "application/json": {"detail": "Not found."}
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        )
    }
)

# Source Member Management API
source_member_add_swagger = swagger_auto_schema(
    operation_description="**Description:** Add users or groups to a source. Requires source_admin permission.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'user_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to add to source'
            ),
            'group_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of group IDs to add to source'
            ),
            'permission': openapi.Schema(
                type=openapi.TYPE_STRING,
                enum=['read', 'read_write', 'full_access', 'source_admin'],
                description='Permission level for new members',
                default='read'
            ),
        }
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Members added successfully",
            examples={
                "application/json": [
                    {
                        "id": 2,
                        "user": {
                            "id": 2,
                            "username": "user2",
                            "email": "user2@example.com",
                            "first_name": "Jane",
                            "last_name": "Smith"
                        },
                        "group": None,
                        "permission": "read",
                        "confirmation_status": "unconfirmed",
                        "status": True,
                        "added_at": "2024-01-01T12:00:00Z"
                    }
                ]
            }
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Permission denied - source_admin required",
            examples={
                "application/json": {"error": "Permission denied"}
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Source, user, or group not found",
            examples={
                "application/json": {"detail": "Not found."}
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        )
    }
)

source_member_remove_swagger = swagger_auto_schema(
    operation_description="**Description:** Remove users from a source. Requires source_admin permission.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'user_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to remove from source'
            ),
        },
        required=['user_ids']
    ),
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="Members removed successfully"
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Permission denied - source_admin required",
            examples={
                "application/json": {"error": "Permission denied"}
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Source not found",
            examples={
                "application/json": {"detail": "Not found."}
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        )
    }
)

# Source Member Update API
source_member_update_swagger = swagger_auto_schema(
    operation_description="**Description:** Update source member permissions and status. Requires source_admin permission.",
    manual_parameters=[
        openapi.Parameter(
            'pk',
            openapi.IN_PATH,
            description="Source ID",
            type=openapi.TYPE_INTEGER,
            required=True,
        ),
        openapi.Parameter(
            'member_id',
            openapi.IN_PATH,
            description="Source member ID",
            type=openapi.TYPE_INTEGER,
            required=True,
        ),
    ],
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'permission': openapi.Schema(
                type=openapi.TYPE_STRING,
                enum=['read', 'read_write', 'full_access', 'source_admin'],
                description='New permission level'
            ),
            'confirmation_status': openapi.Schema(
                type=openapi.TYPE_STRING,
                enum=['confirmed', 'unconfirmed'],
                description='Confirmation status'
            ),
            'status': openapi.Schema(
                type=openapi.TYPE_BOOLEAN,
                description='Active status'
            ),
        }
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Member updated successfully",
            examples={
                "application/json": {
                    "id": 2,
                    "user": {
                        "id": 2,
                        "username": "user2",
                        "email": "user2@example.com",
                        "first_name": "Jane",
                        "last_name": "Smith"
                    },
                    "group": None,
                    "permission": "read_write",
                    "confirmation_status": "confirmed",
                    "status": True,
                    "added_at": "2024-01-01T12:00:00Z"
                }
            }
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Permission denied - source_admin required",
            examples={
                "application/json": {"error": "Permission denied"}
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Source or member not found",
            examples={
                "application/json": {"detail": "Not found."}
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        )
    }
)