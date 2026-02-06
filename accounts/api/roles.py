from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from ..models import Role
from ..serializers import RoleSerializer
from ..utils_response import validation_error_response
from rest_framework.permissions import IsAuthenticated , BasePermission
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from accounts.swagger import (
    role_list_swagger,
    role_create_swagger,
    role_detail_swagger,
    role_update_swagger,
    role_delete_swagger,
)


# class RoleListCreateView(APIView):
#     # permission_classes = [IsAdminUser]
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         roles = Role.objects.all()
#         serializer = RoleSerializer(roles, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = RoleSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RoleListCreateView(ListCreateAPIView):
    serializer_class = RoleSerializer
    queryset = Role.objects.all()

    @role_list_swagger
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @role_create_swagger
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# class RoleDetailView(APIView):
#     # permission_classes = [IsAdminUser]
#     permission_classes = [IsAuthenticated]

#     def get(self, request, pk):
#         try:
#             role = Role.objects.get(pk=pk)
#             serializer = RoleSerializer(role)
#             return Response(serializer.data)
#         except Role.DoesNotExist:
#             return Response(
#                 {"error": "Role not found"}, status=status.HTTP_404_NOT_FOUND
#             )

#     def patch(self, request, pk):
#         try:
#             role = Role.objects.get(pk=pk)
#             serializer = RoleSerializer(role, data=request.data, partial=True)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         except Role.DoesNotExist:
#             return Response(
#                 {"error": "Role not found"}, status=status.HTTP_404_NOT_FOUND
#             )


class RoleDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = RoleSerializer
    queryset = Role.objects.all()
    http_method_names = ['get', 'patch', 'delete']

    @role_detail_swagger
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @role_update_swagger
    def patch(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    @role_delete_swagger
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
