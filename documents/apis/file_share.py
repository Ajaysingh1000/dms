from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from documents.services.file_share_service import share_file_bulk
from documents.services.file_share_service import get_shared_file_response
from documents.services.file_share_service import revoke_file_share
from documents.swaggers.file_share import (
        revoke_share_schema,
        share_file_schema,
        shared_file_access_schema
    
    )


class ShareFileAPIView(APIView):
    """
    POST → Share file with multiple emails
    """

    @share_file_schema
    def post(self, request, file_id):
        emails = request.data.get("emails")
        expiry = request.data.get("expiry")

        try:
            file_obj, shares = share_file_bulk(
                file_id=file_id,
                emails=emails,
                expiry_key=expiry,
                user=request.user
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "file_id": file_obj.id,
                "expiry": expiry,
                "shares": [
                    {
                        "share_id": s.id,
                        "email": s.email,
                        "expires_at": s.expires_at,
                        "share_link": f"{settings.FRONTEND_URL}/shared/{s.token}",
                    }
                    for s in shares
                ]
            },
            status=status.HTTP_201_CREATED
        )


class SharedFileAccessAPIView(APIView):
    """
    GET → Access shared file via token (no auth required)
    """

    authentication_classes = []
    permission_classes = []

    @shared_file_access_schema
    def get(self, request, token):
        try:
            return get_shared_file_response(token=token)
        except PermissionError:
            return Response(
                {"error": "Shared link expired or revoked"},
                status=status.HTTP_403_FORBIDDEN
            )

class RevokeFileShareAPIView(APIView):
    """
    POST → Revoke a shared file link
    """

    @revoke_share_schema
    def post(self, request, file_id, share_id):
        try:
            revoke_file_share(
                file_id=file_id,
                share_id=share_id,
                user=request.user
            )
        except Exception:
            return Response(
                {"error": "Share not found or already revoked"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {"status": "revoked"},
            status=status.HTTP_200_OK
        )
