from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status


user_profile_list_swagger = swagger_auto_schema(
    operation_description="**Description:** Get list of all user profiles (Admin only).",
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="List of user profiles",
            examples={
                "application/json": [
                    {
                        "id": 1,
                        "user": {
                            "id": 1,
                            "username": "test@gmail.com",
                            "email": "test@gmail.com",
                            "first_name": "",
                            "last_name": ""
                        },
                        "employee_code": "1000",
                        "mfa_enabled": False,
                        "confirmation_status": "confirmed",
                        "role": "user",
                        "is_enabled": True,
                        "created_at": "2026-02-05T11:24:00Z",
                        "updated_at": "2026-02-05T11:25:00Z"
                    }
                ]
            }
        ),
        status.HTTP_401_UNAUTHORIZED: openapi.Response(
            description="Authentication required",
            examples={
                "application/json": {"detail": "Authentication credentials were not provided."}
            }
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Admin access required",
            examples={
                "application/json": {"detail": "You do not have permission to perform this action."}
            }
        ),
    }
)


user_profile_update_swagger = swagger_auto_schema(
    operation_description="**Description:** Update user profile (Admin only).",
    manual_parameters=[
        openapi.Parameter(
            'user_id',
            openapi.IN_PATH,
            description="User ID",
            type=openapi.TYPE_INTEGER,
            required=True,
        ),
    ],
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'employee_code': openapi.Schema(type=openapi.TYPE_STRING, description='Employee code'),
            'mfa_enabled': openapi.Schema(type=openapi.TYPE_BOOLEAN, description='MFA enabled status'),
            'confirmation_status': openapi.Schema(type=openapi.TYPE_STRING, enum=['confirmed', 'unconfirmed'], description='Confirmation status'),
            'role': openapi.Schema(type=openapi.TYPE_STRING, enum=['user', 'admin'], description='User role'),
            'is_enabled': openapi.Schema(type=openapi.TYPE_BOOLEAN, description='Account enabled status')
        }
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="User profile updated successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "user": {
                        "id": 1,
                        "username": "test@gmail.com",
                        "email": "test@gmail.com",
                        "first_name": "",
                        "last_name": ""
                    },
                    "employee_code": "1000",
                    "mfa_enabled": False,
                    "confirmation_status": "confirmed",
                    "role": "admin",
                    "is_enabled": True,
                    "created_at": "2026-02-05T11:24:00Z",
                    "updated_at": "2026-02-05T11:25:00Z"
                }
            }
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Validation errors",
            examples={
                "application/json": {"error": "PROFILE_NOT_FOUND", "message": "User profile not found"}
            }
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Admin access required",
            examples={
                "application/json": {"detail": "You do not have permission to perform this action."}
            }
        ),
    }
)


user_profile_delete_swagger = swagger_auto_schema(
    operation_description="**Description:** Delete user (Admin only).",
    manual_parameters=[
        openapi.Parameter(
            'user_id',
            openapi.IN_PATH,
            description="User ID",
            type=openapi.TYPE_INTEGER,
            required=True,
        ),
    ],
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="User deleted successfully",
            examples={
                "application/json": {"message": "User deleted successfully"}
            }
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="User not found",
            examples={
                "application/json": {"error": "USER_NOT_FOUND", "message": "User not found"}
            }
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Admin access required",
            examples={
                "application/json": {"detail": "You do not have permission to perform this action."}
            }
        ),
    }
)
