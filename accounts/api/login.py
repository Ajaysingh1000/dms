from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from django.contrib.auth import get_user_model
from django.utils import timezone
from django.conf import settings

from rest_framework_simplejwt.tokens import RefreshToken

from accounts.models import Invitation
from accounts.serializers import (
    UserCreateSerializer,
    SetPasswordSerializer,
    LoginSerializer,
    UserInfoSerializer,
)
from accounts.utils_response import validation_error_response, error_response
from accounts.swagger import (
    set_password_swagger,
    login_swagger,
    create_user_swagger,
)
from accounts.models import UserProfile

User = get_user_model()


class SetPasswordView(APIView):
    permission_classes = [AllowAny]

    @set_password_swagger
    def post(self, request, token):
        invitation = Invitation.objects.filter(token=token).first()

        if not invitation or not invitation.is_valid():
            return error_response("INVALID_INVITATION", "Invalid or expired invitation")

        serializer = SetPasswordSerializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)

        user = User.objects.get(email=invitation.email)
        user.set_password(serializer.validated_data["password"])
        user.is_active = True
        user.save()

        profile = UserProfile.objects.filter(user=user).first()
        if profile:
            profile.confirmation_status = 'confirmed'
            profile.save()

        invitation.delete()

        return Response({"message": "Password set successfully"})


class LoginView(APIView):
    permission_classes = [AllowAny]

    @login_swagger
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)

        user = serializer.validated_data["user"]
        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "user_id": user.id,
                "email": user.email,
            }
        )


class CreateUserView(APIView):

    @create_user_swagger
    def post(self, request):
        serializer = UserCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)

        user = serializer.save()
        employee_code = request.data.get('employee_code')

        Invitation.objects.filter(email=user.email).delete()
        UserProfile.objects.create(
            user=user,
            employee_code=employee_code,
            confirmation_status='unconfirmed'
        )

        invitation = Invitation.objects.create(
            email=user.email,
            invited_by=request.user,
            expires_at=timezone.now() + timezone.timedelta(days=7),
        )

        invitation_link = f"{settings.BASE_URL}/auth/verify/{invitation.token}"

        from accounts.utils import SendVerificationEmail

        SendVerificationEmail(user.email, user.username, invitation_link)

        return Response(
            {"message": "User created and invitation sent"},
            status=status.HTTP_201_CREATED,
        )
