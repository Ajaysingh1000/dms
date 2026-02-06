from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
from ..models import Source, SourceMember, Group
from ..serializers import SourceSerializer, SourceMemberSerializer
from ..permissions import SourcePermission, can_user_admin_source
from ..utils_response import validation_error_response, error_response
from ..swagger import (
    source_list_create_swagger,
    source_create_swagger,
    source_detail_swagger,
    source_update_swagger,
    source_member_add_swagger,
    source_member_remove_swagger,
    source_member_update_swagger,
)

User = get_user_model()


class SourceListCreateView(generics.ListCreateAPIView):
    serializer_class = SourceSerializer
    permission_classes = [IsAuthenticated]

    @source_list_create_swagger
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @source_create_swagger
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Source.objects.none()
        # Only show sources user has access to
        user_sources = SourceMember.objects.filter(user=self.request.user).values_list('source', flat=True)
        queryset = Source.objects.filter(id__in=user_sources)
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset

    def perform_create(self, serializer):
        source = serializer.save(created_by=self.request.user)
        # Creator gets source_admin permission
        SourceMember.objects.create(
            source=source,
            user=self.request.user,
            permission='source_admin',
            confirmation_status='confirmed'
        )


class SourceDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SourceSerializer
    permission_classes = [IsAuthenticated, SourcePermission]
    http_method_names = ['get', 'patch', 'delete']
    
    @source_detail_swagger
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @source_update_swagger
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)

    @source_update_swagger
    def patch(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    @source_detail_swagger
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
    
    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Source.objects.none()
        user_sources = SourceMember.objects.filter(user=self.request.user).values_list('source', flat=True)
        return Source.objects.filter(id__in=user_sources)


class SourceMemberView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return SourceMember.objects.none()
        return SourceMember.objects.filter(source__members__user=self.request.user)

    @source_member_add_swagger
    def post(self, request, pk):
        source = get_object_or_404(Source, pk=pk)
        
        # Only source admins can add members
        if not can_user_admin_source(request.user, source):
            return error_response("PERMISSION_DENIED", "Permission denied", status.HTTP_403_FORBIDDEN)
        
        user_ids = request.data.get('user_ids', [])
        group_ids = request.data.get('group_ids', [])
        permission = request.data.get('permission', 'read')
        
        members_created = []
        
        # Add users
        for user_id in user_ids:
            user = get_object_or_404(User, pk=user_id)
            member, created = SourceMember.objects.get_or_create(
                source=source,
                user=user,
                defaults={'permission': permission}
            )
            if created:
                members_created.append(member)
        
        # Add groups
        for group_id in group_ids:
            group = get_object_or_404(Group, pk=group_id)
            for user in group.members.all():
                member, created = SourceMember.objects.get_or_create(
                    source=source,
                    user=user,
                    defaults={'permission': permission, 'group': group}
                )
                if created:
                    members_created.append(member)
        
        serializer = SourceMemberSerializer(members_created, many=True)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @source_member_remove_swagger
    def delete(self, request, pk):
        source = get_object_or_404(Source, pk=pk)
        
        # Only source admins can remove members
        if not can_user_admin_source(request.user, source):
            return error_response("PERMISSION_DENIED", "Permission denied", status.HTTP_403_FORBIDDEN)
        
        user_ids = request.data.get('user_ids', [])
        SourceMember.objects.filter(source=source, user_id__in=user_ids).delete()
        
        return Response(status=status.HTTP_204_NO_CONTENT)


class SourceMemberUpdateView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return SourceMember.objects.none()
        return SourceMember.objects.filter(source__members__user=self.request.user)

    @source_member_update_swagger
    def patch(self, request, pk, member_id):
        source = get_object_or_404(Source, pk=pk)
        member = get_object_or_404(SourceMember, pk=member_id, source=source)
        
        # Only source admins can update member permissions
        if not can_user_admin_source(request.user, source):
            return error_response("PERMISSION_DENIED", "Permission denied", status.HTTP_403_FORBIDDEN)
        
        if 'permission' in request.data:
            member.permission = request.data['permission']
        if 'confirmation_status' in request.data:
            member.confirmation_status = request.data['confirmation_status']
        if 'status' in request.data:
            member.status = request.data['status']
        
        member.save()
        
        serializer = SourceMemberSerializer(member)
        return Response(serializer.data)
