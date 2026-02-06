from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from documents.services.tag_service import (
    add_tag,
    remove_tag,
    list_file_tags
)

from documents.swaggers.tags import (
    add_tag_schema,
    remove_tag_schema,
    list_tags_schema
)

class AddTagAPIVIew(APIView):
    """
    POST -> Add tag to file
    """
    @add_tag_schema
    def post(self, request, file_id):
        tag = request.data.get("tag")

        if not tag:
            return Response(
                {"error":"tag is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        add_tag(file_id=file_id, tag=tag)

        return Response(
            {"status":"tag_added"},
            status=status.HTTP_201_CREATED
        )
    
class RemoveTagAPIView(APIView):
    """
    DELETE -> Remove tag from file
    """
    @remove_tag_schema
    def delete(self, request, file_id):
        tag = request.data.get("tag")

        if not tag:
            return Response(
                {"error":"tag is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        remove_tag(file_id=file_id, tag=tag)

        return Response(status=status.HTTP_204_NO_CONTENT)

class ListTagsAPIView(APIView):
    """
    GET -> List tags for a file
    """
    @list_tags_schema
    def get(self, request, file_id):
        tags = list_file_tags(file_id=file_id)

        return Response(
            {"tags":tags},
            status=status.HTTP_200_OK
        )