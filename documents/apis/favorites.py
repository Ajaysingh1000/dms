from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from documents.utils.dev_user import get_dev_user
from documents.swaggers.favorites import (
    mark_favorite_schema,
    unmark_favorite_schema,
    list_favorites_schema
)

from documents.services.favorite_service import (
    mark_favorite, 
    unmark_favorite,
    list_favorite_files
)

from documents.services.audit_service import log_event

class MarkFavoriteAPIView(APIView):
    """
    POST → Mark file as favorite
    """
    @mark_favorite_schema
    def post(self, request, file_id):
        mark_favorite(
            user=get_dev_user(),
            file_id=file_id
        )

        log_event(
            actor=get_dev_user(),
            action="FILE_FAVORITED",
            entity_type="file",
            entity_id=file_id,
        )


        return Response(
            {"status": "marked_favorite"},
            status=status.HTTP_200_OK
        )

class UnmarkFavoriteAPIView(APIView):
    """
    DELETE → Remove file from favorites
    """
    @unmark_favorite_schema
    def delete(self, request, file_id):
        unmark_favorite(
            user=get_dev_user(),
            file_id=file_id
        )

        log_event(
            actor=get_dev_user(),
            action="FILE_UNFAVORITED",
            entity_type="file",
            entity_id=file_id,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)

class FavoriteListAPIView(APIView):
    """
    GET → List favorite files
    """
    @list_favorites_schema
    def get(self, request):
        files = list_favorite_files(user=get_dev_user())

        return Response(
            [
                {
                    "id": f.id,
                    "name": f.name,
                    "created_at": f.created_at,
                    "size": f.current_version.size,
                    "last_modified_at": f.last_modified_at,
                    "current_version_id": f.current_version_id,
                    "is_favorite": True,
                    "tags": [t.name for t in f.tags.all()]
                }
                for f in files
            ],
            status=status.HTTP_200_OK
        )
