from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from django.utils import timezone

from accounts.models import UserProfile, Invitation
from accounts.serializers import UserProfileSerializer
from accounts.permissions import IsAdminUser
from accounts.utils_response import validation_error_response, error_response
from accounts.swagger import (
    user_profile_list_swagger,
    user_profile_update_swagger,
    user_profile_delete_swagger
)
from django.conf import settings

User = get_user_model()


class UserProfileListView(APIView):
    permission_classes = [IsAdminUser]

    @user_profile_list_swagger
    def get(self, request):
        profiles = UserProfile.objects.select_related('user').all()
        serializer = UserProfileSerializer(profiles, many=True)
        return Response(serializer.data)


class UserProfileUpdateDestroyView(APIView):
    permission_classes = [IsAdminUser]

    @user_profile_update_swagger
    def patch(self, request, user_id):
        try:
            profile = UserProfile.objects.get(user_id=user_id)
            serializer = UserProfileSerializer(profile, data=request.data, partial=True)
            if not serializer.is_valid():
                return validation_error_response(serializer.errors)
            serializer.save()
            return Response(serializer.data)
        except UserProfile.DoesNotExist:
            return error_response("PROFILE_NOT_FOUND", "User profile not found")
    
    @user_profile_delete_swagger
    def delete(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            user.delete()
            return Response({"message": "User deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except User.DoesNotExist:
            return error_response("USER_NOT_FOUND", "User not found")

class UsersAPIView(APIView):
    permission_classes = [IsAdminUser]

    @user_profile_list_swagger
    def get(self, request):
        profiles = UserProfile.objects.select_related('user')
        profiles = profiles.filter(role=UserProfile.USER)
        serializer = UserProfileSerializer(profiles, many=True)
        return Response(serializer.data)
