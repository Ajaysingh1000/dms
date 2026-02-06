from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


set_password_swagger = swagger_auto_schema(
    operation_description="**Description:** Set password for user account using invitation token.",
    manual_parameters=[
        openapi.Parameter(
            'token',
            openapi.IN_PATH,
            description="Invitation token UUID",
            type=openapi.TYPE_STRING,
            required=True,
        ),
    ],
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'password': openapi.Schema(type=openapi.TYPE_STRING, description='New password (min 8 characters)'),
            'confirm_password': openapi.Schema(type=openapi.TYPE_STRING, description='Confirm password'),
        },
        required=['password', 'confirm_password']
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Password set successfully",
            examples={
                "application/json": {"message": "Password set successfully"}
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Invalid or expired invitation / Validation errors",
            examples={
                "application/json": {"error": "Invalid or expired invitation"}
            },
        ),
    },
)

login_swagger = swagger_auto_schema(
    operation_description="**Description:** Authenticate user and return JWT tokens.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'email': openapi.Schema(type=openapi.TYPE_STRING, description='User email address'),
            'password': openapi.Schema(type=openapi.TYPE_STRING, description='User password'),
        },
        required=['email', 'password']
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Successful login - JWT tokens returned",
            examples={
                "application/json": {
                    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
                    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
                    "user_id": 1,
                    "email": "user@example.com"
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Invalid credentials or account not activated",
            examples={
                "application/json": {"non_field_errors": ["Invalid credentials"]}
            },
        ),
    },
)

create_user_swagger = swagger_auto_schema(
    operation_description="**Description:** Create a new user account and send invitation email.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'email': openapi.Schema(type=openapi.TYPE_STRING, description='User email address'),
        },
        required=['email']
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="User created successfully and invitation sent",
            examples={
                "application/json": {"message": "User created and invitation sent"}
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Email already exists or validation errors",
            examples={
                "application/json": {"email": ["Email already exists"]}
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