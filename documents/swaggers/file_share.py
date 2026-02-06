from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status


share_file_schema = swagger_auto_schema(
    operation_summary="Share file",
    operation_description="""
    Share a file with multiple email addresses.

    - All emails receive the same expiration
    - Each email gets a unique secure link
    - Access is read-only
    """,
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["emails", "expiry"],
        properties={
            "emails": openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_STRING, format="email"),
            ),
            "expiry": openapi.Schema(
                type=openapi.TYPE_STRING,
                enum=["15m", "30m", "1hr", "4hr", "12hr", "1d", "2d", "7d", "never"],
            ),
        },
    ),
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="File shared",
            examples={
                "application/json": {
                    "file_id": "uuid",
                    "expiry": "1d",
                    "shares": [
                        {
                            "email": "user@example.com",
                            "share_id": "uuid",
                            "expires_at": "2025-01-25T10:00:00Z",
                            "share_link": "https://dms.example.com/shared/<token>"
                        }
                    ]
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Invalid request"
        ),
    },
)


revoke_share_schema = swagger_auto_schema(
    operation_summary="Revoke shared file link",
    operation_description="""
    Revokes a shared file link.

    - Link becomes invalid immediately
    - Other shares of the same file are unaffected
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
        openapi.Parameter(
            "share_id",
            openapi.IN_PATH,
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Share revoked",
            examples={
                "application/json": {"status": "revoked"}
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Share not found or already revoked",
        ),
    },
)


shared_file_access_schema = swagger_auto_schema(
    operation_summary="Access shared file",
    operation_description="""
    Access a shared file using a secure link.

    - No authentication required
    - Link opens file directly in browser
    - Access is read-only
    - Link may expire or be revoked
    """,
    manual_parameters=[
        openapi.Parameter(
            name="token",
            in_=openapi.IN_PATH,
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
            description="Secure share token"
        )
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Shared file content (inline)",
            schema=openapi.Schema(
                type=openapi.TYPE_STRING,
                format="binary"
            ),
        ),
        status.HTTP_403_FORBIDDEN: openapi.Response(
            description="Share link expired or revoked",
            examples={
                "application/json": {
                    "error": "Shared link expired or revoked"
                }
            }
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="Invalid share token",
            examples={
                "application/json": {
                    "detail": "Not found."
                }
            }
        ),
    },
)
