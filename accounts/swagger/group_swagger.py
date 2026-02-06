from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


# Group List/Create API
group_list_create_swagger = swagger_auto_schema(
    operation_description="**Description:** List all groups user is a member of or create a new group.",
    manual_parameters=[
        openapi.Parameter(
            'search',
            openapi.IN_QUERY,
            description="Search groups by name (case-insensitive)",
            type=openapi.TYPE_STRING,
            required=False,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="List of groups",
            examples={
                "application/json": [
                    {
                        "id": 1,
                        "name": "Development Team",
                        "description": "Main development team",
                        "created_by": {
                            "id": 1,
                            "username": "admin",
                            "email": "admin@example.com",
                            "first_name": "Admin",
                            "last_name": "User"
                        },
                        "created_at": "2024-01-01T10:00:00Z",
                        "updated_at": "2024-01-01T10:00:00Z",
                        "members": [
                            {
                                "id": 1,
                                "username": "user1",
                                "email": "user1@example.com",
                                "first_name": "John",
                                "last_name": "Doe"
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

group_create_swagger = swagger_auto_schema(
    operation_description="**Description:** Create a new group. User becomes a member automatically.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Group name'),
            'description': openapi.Schema(type=openapi.TYPE_STRING, description='Group description'),
            'member_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to add as members'
            ),
        },
        required=['name']
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Group created successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Development Team",
                    "description": "Main development team",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "created_at": "2024-01-01T10:00:00Z",
                    "updated_at": "2024-01-01T10:00:00Z",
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

# Group Detail API
group_detail_swagger = swagger_auto_schema(
    operation_description="**Description:** Retrieve, update or delete a specific group.",
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Group details",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Development Team",
                    "description": "Main development team",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "created_at": "2024-01-01T10:00:00Z",
                    "updated_at": "2024-01-01T10:00:00Z",
                    "members": [
                        {
                            "id": 1,
                            "username": "user1",
                            "email": "user1@example.com",
                            "first_name": "John",
                            "last_name": "Doe"
                        }
                    ]
                }
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Group not found",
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

group_update_swagger = swagger_auto_schema(
    operation_description="**Description:** Update group details.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Group name'),
            'description': openapi.Schema(type=openapi.TYPE_STRING, description='Group description'),
            'member_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to set as members'
            ),
        }
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Group updated successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Updated Team Name",
                    "description": "Updated description",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "created_at": "2024-01-01T10:00:00Z",
                    "updated_at": "2024-01-01T12:00:00Z",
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
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Group not found",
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

# Group Member Management API
group_member_add_swagger = swagger_auto_schema(
    operation_description="**Description:** Add members to a group.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'member_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to add as members'
            ),
        },
        required=['member_ids']
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Members added successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Development Team",
                    "description": "Main development team",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "created_at": "2024-01-01T10:00:00Z",
                    "updated_at": "2024-01-01T10:00:00Z",
                    "members": [
                        {
                            "id": 2,
                            "username": "user2",
                            "email": "user2@example.com",
                            "first_name": "Jane",
                            "last_name": "Smith"
                        }
                    ]
                }
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Group not found",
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

group_member_remove_swagger = swagger_auto_schema(
    operation_description="**Description:** Remove members from a group.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'member_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to remove from members'
            ),
        },
        required=['member_ids']
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Members removed successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Development Team",
                    "description": "Main development team",
                    "created_by": {
                        "id": 1,
                        "username": "admin",
                        "email": "admin@example.com",
                        "first_name": "Admin",
                        "last_name": "User"
                    },
                    "created_at": "2024-01-01T10:00:00Z",
                    "updated_at": "2024-01-01T10:00:00Z",
                    "members": []
                }
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Group not found",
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