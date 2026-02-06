from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from documents.utils.dev_user import get_dev_user

from documents.services.search_service import search_files
from documents.swaggers.search import file_search_schema

from documents.services.search_service import search_files_by_meta_tag
from documents.swaggers.search import meta_tag_search_schema

class FileSearchAPIView(APIView):
    """
    Get -> Global file seach by name.
    """
    @file_search_schema
    def get(self, request):
        query = request.query_params.get("search")

        if not query:
            return Response(
                {"error":"search query is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        user = request.user

        files = search_files(
            user=user,
            query=query
        )

        return Response(
            [
                {
                    "id": f.id,
                    "name": f.name,
                    "created_at": f.created_at,
                    "last_modified_at": f.last_modified_at,
                    "current_version_id": f.current_version_id,
                    "size": f.current_version.size,
                    "is_favorite": f.is_favorite,
                    "tags":[t.name for t in f.tags.all()],
                }
                for f in files
            ],
            status=status.HTTP_200_OK
        )
  

class MetaTagSearchAPIView(APIView):
    """
    GET → Search files using meta-tag key and value
    """
    @meta_tag_search_schema
    def get(self, request):
        meta_key = request.query_params.get("meta_key")
        meta_value = request.query_params.get("meta_value")

        if not meta_key or not meta_value:
            return Response(
                {"error": "meta_key and meta_value are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = request.user

        files = search_files_by_meta_tag(
            user=user,
            meta_key=meta_key,
            meta_value=meta_value
        )

        return Response(
            [
                {
                    "id": f.id,
                    "name": f.name,
                    "created_at": f.created_at,
                    "last_modified_at": f.last_modified_at,
                    "current_version_id": f.current_version_id,
                    "size": f.current_version.size,
                    "is_favorite": f.is_favorite,
                    "tags":[t.name for t in f.tags.all()],
                }
                for f in files
            ],
            status=status.HTTP_200_OK
        )