from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from accounts.models import SourceTag
from accounts.serializers import SourceTagSerializer
from accounts.utils_response import validation_error_response, error_response
from accounts.swagger import (
    source_tag_list_swagger,
    source_tag_create_swagger,
    source_tag_detail_swagger,
    source_tag_update_swagger,
    source_tag_delete_swagger,
)


class SourceTagListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    @source_tag_list_swagger
    def get(self, request):
        source_id = request.query_params.get('source_id')
        if source_id:
            tags = SourceTag.objects.filter(source_id=source_id)
        else:
            tags = SourceTag.objects.all()
        serializer = SourceTagSerializer(tags, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @source_tag_create_swagger
    def post(self, request):
        source_ids = request.data.get('source')
        if isinstance(source_ids, list):
            tags_data = [{
                'name': request.data.get('name'),
                'background_color': request.data.get('background_color', '#3B4A6B'),
                'source': source_id
            } for source_id in source_ids]
            serializer = SourceTagSerializer(data=tags_data, many=True)
        else:
            serializer = SourceTagSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return validation_error_response(serializer.errors)


class SourceTagDetailView(APIView):
    permission_classes = [IsAuthenticated]
    http_method_names = ['get']

    def get_object(self, pk):
        try:
            return SourceTag.objects.get(pk=pk)
        except SourceTag.DoesNotExist:
            return None

    @source_tag_detail_swagger
    def get(self, request, pk):
        tag = self.get_object(pk)
        if not tag:
            return error_response("NOT_FOUND", "Tag not found", status.HTTP_404_NOT_FOUND)
        serializer = SourceTagSerializer(tag)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @source_tag_update_swagger
    def patch(self, request, pk):
        tag = self.get_object(pk)
        if not tag:
            return error_response("NOT_FOUND", "Tag not found", status.HTTP_404_NOT_FOUND)
        serializer = SourceTagSerializer(tag, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return validation_error_response(serializer.errors)

    @source_tag_delete_swagger
    def delete(self, request, pk):
        tag = self.get_object(pk)
        if not tag:
            return error_response("NOT_FOUND", "Tag not found", status.HTTP_404_NOT_FOUND)
        tag.delete()
        return Response({"message": "Tag deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
