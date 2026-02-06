from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from documents.services.meta_tag_service import (
    create_meta_tag,
    list_meta_tags,
)

from documents.swaggers.meta_tag import(
    create_meta_tag_schema,
    list_meta_tags_schema,
)

class CreateMetadataKeyAPIView(APIView):
    """
    POST → Create metadata key (global or folder-scoped)
    """

    @create_meta_tag_schema
    def post(self, request):
        name = request.data.get("name")
        source_id = request.data.get("source_id")

        if not name or not source_id:
            return Response(
                {"error": "name and source_id are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            tag = create_meta_tag(
                name=name,
                source_id=source_id,
                user=request.user
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        return Response(
            {
                "id": tag.id,
                "name": tag.name,
                "source_id": tag.source_id,
            },
            status=status.HTTP_201_CREATED
        )


class ListMetadataKeysAPIView(APIView):
    """
    GET → List metadata keys (global or folder-scoped)
    """

    @list_meta_tags_schema
    def get(self, request):
        source_id = request.query_params.get("source_id")

        if not source_id:
            return Response(
                {"error": "source_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        tags = list_meta_tags(source_id=source_id)

        return Response(
            [
                {
                    "id": tag.id,
                    "name": tag.name,
                    "source_id": source_id
                }
                for tag in tags
            ],
            status=status.HTTP_200_OK
        )
