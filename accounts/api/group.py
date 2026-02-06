from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from ..models import Group
from ..serializers import GroupSerializer
from ..utils_response import validation_error_response
from ..swagger import (
    group_list_create_swagger,
    group_create_swagger,
    group_detail_swagger,
    group_update_swagger,
    group_member_add_swagger,
    group_member_remove_swagger,
)


class GroupListCreateView(generics.ListCreateAPIView):
    serializer_class = GroupSerializer
    permission_classes = [IsAuthenticated]

    @group_list_create_swagger
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @group_create_swagger
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Group.objects.none()
        queryset = Group.objects.filter(members=self.request.user).distinct()
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset

    def perform_create(self, serializer):
        group = serializer.save(created_by=self.request.user)
        group.members.add(self.request.user)


class GroupDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = GroupSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'patch', 'delete']

    @group_detail_swagger
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    # @group_update_swagger
    # def put(self, request, *args, **kwargs):
    #     return super().put(request, *args, **kwargs)

    @group_update_swagger
    def patch(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    @group_detail_swagger
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Group.objects.none()
        return Group.objects.filter(members=self.request.user)


class GroupMemberView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Group.objects.none()
        return Group.objects.filter(members=self.request.user)

    @group_member_add_swagger
    def post(self, request, pk):
        group = get_object_or_404(Group, pk=pk, members=request.user)
        member_ids = request.data.get('member_ids', [])
        
        for member_id in member_ids:
            group.members.add(member_id)
        
        serializer = GroupSerializer(group)
        return Response(serializer.data)

    @group_member_remove_swagger
    def delete(self, request, pk):
        group = get_object_or_404(Group, pk=pk, members=request.user)
        member_ids = request.data.get('member_ids', [])
        
        for member_id in member_ids:
            group.members.remove(member_id)
        
        serializer = GroupSerializer(group)
        return Response(serializer.data)