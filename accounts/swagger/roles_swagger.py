from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


role_list_swagger = swagger_auto_schema(
    operation_description="**Description:** Retrieve a list of all roles.",
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Successful Response - List of Roles",
            examples={
                "application/json": [
                    {
                        "id": 1,
                        "name": "Admin",
                        "description": "Administrator role with full access",
                        "users": [
                            {
                                "id": 1,
                                "username": "admin@example.com",
                                "email": "admin@example.com",
                                "first_name": "Admin",
                                "last_name": "User"
                            }
                        ]
                    }
                ]
            },
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            },
        ),
    },
)

role_create_swagger = swagger_auto_schema(
    operation_description="**Description:** Create a new role.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Role name (unique)'),
            'description': openapi.Schema(type=openapi.TYPE_STRING, description='Role description'),
            'user_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to assign to this role'
            ),
        },
        required=['name']
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="Role created successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Manager",
                    "description": "Manager role with limited access",
                    "users": []
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Validation errors",
            examples={
                "application/json": {"name": ["This field is required."]}
            },
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            },
        ),
    },
)

role_detail_swagger = swagger_auto_schema(
    operation_description="**Description:** Retrieve a specific role by ID.",
    manual_parameters=[
        openapi.Parameter(
            'pk',
            openapi.IN_PATH,
            description="Role ID",
            type=openapi.TYPE_INTEGER,
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Successful Response - Role Details",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Admin",
                    "description": "Administrator role with full access",
                    "users": [
                        {
                            "id": 1,
                            "username": "admin@example.com",
                            "email": "admin@example.com",
                            "first_name": "Admin",
                            "last_name": "User"
                        }
                    ]
                }
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Role not found",
            examples={
                "application/json": {"detail": "Not found."}
            },
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            },
        ),
    },
)

role_update_swagger = swagger_auto_schema(
    operation_description="**Description:** Update a specific role (partial update).",
    manual_parameters=[
        openapi.Parameter(
            'pk',
            openapi.IN_PATH,
            description="Role ID",
            type=openapi.TYPE_INTEGER,
            required=True,
        ),
    ],
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING, description='Role name (unique)'),
            'description': openapi.Schema(type=openapi.TYPE_STRING, description='Role description'),
            'user_ids': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_INTEGER),
                description='List of user IDs to assign to this role'
            ),
        }
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Role updated successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "name": "Updated Manager",
                    "description": "Updated manager role description",
                    "users": []
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Validation errors",
            examples={
                "application/json": {"name": ["Role with this name already exists."]}
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Role not found",
            examples={
                "application/json": {"detail": "Not found."}
            },
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            },
        ),
    },
)

role_delete_swagger = swagger_auto_schema(
    operation_description="**Description:** Delete a specific role.",
    manual_parameters=[
        openapi.Parameter(
            'pk',
            openapi.IN_PATH,
            description="Role ID",
            type=openapi.TYPE_INTEGER,
            required=True,
        ),
    ],
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="Role deleted successfully"
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Role not found",
            examples={
                "application/json": {"detail": "Not found."}
            },
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            },
        ),
    },
)