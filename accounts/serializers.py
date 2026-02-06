from rest_framework import serializers
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password
from .models import Role, Group, Source, SourceMember, SourceTag, UserProfile

User = get_user_model()


class UserCreateSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["email"],
            email=validated_data["email"],
            is_active=False,
        )
        return user


class SetPasswordSerializer(serializers.Serializer):
    password = serializers.CharField(min_length=8, write_only=True)
    confirm_password = serializers.CharField(min_length=8, write_only=True)

    def validate(self, data):
        if data["password"] != data["confirm_password"]:
            raise serializers.ValidationError("Passwords do not match")

        validate_password(data["password"])
        return data


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        try:
            user = User.objects.get(email=data["email"])
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid credentials")

        if not user.is_active:
            raise serializers.ValidationError("Account not activated")

        user = authenticate(username=user.username, password=data["password"])
        if not user:
            raise serializers.ValidationError("Invalid credentials")

        return {"user": user}


class UserInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name"]


class RoleSerializer(serializers.ModelSerializer):
    users = UserInfoSerializer(many=True, read_only=True)
    user_ids = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        many=True,
        write_only=True,
        source="users",
        required=False,
    )

    class Meta:
        model = Role
        fields = ["id", "name", "description", "users", "user_ids"]


class GroupSerializer(serializers.ModelSerializer):
    members = UserInfoSerializer(many=True, read_only=True)
    member_ids = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        many=True,
        write_only=True,
        source="members",
        required=False,
    )
    created_by = UserInfoSerializer(read_only=True)

    class Meta:
        model = Group
        fields = ["id", "name", "description", "created_by", "created_at", "updated_at", "members", "member_ids"]
        read_only_fields = ["created_by", "created_at", "updated_at"]
    
    def validate_name(self, value):
        if self.instance:
            if Group.objects.filter(name=value).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError("A group with this name already exists")
        else:
            if Group.objects.filter(name=value).exists():
                raise serializers.ValidationError("A group with this name already exists")
        return value


class SourceTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = SourceTag
        fields = ['id', 'name', 'background_color', 'source', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class SourceMemberSerializer(serializers.ModelSerializer):
    user = UserInfoSerializer(read_only=True)
    group = GroupSerializer(read_only=True)
    
    class Meta:
        model = SourceMember
        fields = ["id", "user", "group", "permission", "confirmation_status", "status", "added_at"]


class SourceSerializer(serializers.ModelSerializer):
    members = SourceMemberSerializer(many=True, read_only=True)
    created_by = UserInfoSerializer(read_only=True)
    source_tags = SourceTagSerializer(many=True, read_only=True)
    
    class Meta:
        model = Source
        fields = ["id", "name", "description", "default_access", "doc_summary", "created_at", "created_by", "members", "source_tags"]
        read_only_fields = ["created_by", "created_at"]
    
    def validate_name(self, value):
        if self.instance:
            if Source.objects.filter(name=value).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError("A source with this name already exists")
        else:
            if Source.objects.filter(name=value).exists():
                raise serializers.ValidationError("A source with this name already exists")
        return value


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserInfoSerializer(read_only=True)
    email = serializers.EmailField(write_only=True)
    
    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'email', 'employee_code', 'mfa_enabled', 'confirmation_status', 'role', 'is_enabled', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
