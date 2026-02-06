from rest_framework.permissions import BasePermission
from .models import SourceMember, UserProfile


class IsAdminUser(BasePermission):
    """Permission class to check if user is admin"""
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        try:
            profile = UserProfile.objects.get(user=request.user)
            return profile.role == 'admin'
        except UserProfile.DoesNotExist:
            return False


class SourcePermission(BasePermission):
    """Custom permission to check source access levels"""
    
    def has_object_permission(self, request, view, obj):
        # Check if user has access to the source
        try:
            member = SourceMember.objects.get(source=obj, user=request.user)
            
            # Check based on HTTP method and permission level
            if request.method in ['GET', 'HEAD', 'OPTIONS']:
                return member.permission in ['read', 'read_write', 'full_access', 'source_admin']
            elif request.method in ['POST', 'PUT', 'PATCH']:
                return member.permission in ['read_write', 'full_access', 'source_admin']
            elif request.method == 'DELETE':
                return member.permission in ['full_access', 'source_admin']
            
        except SourceMember.DoesNotExist:
            return False
        
        return False


def get_user_source_permission(user, source):
    """Get user's permission level for a source"""
    try:
        member = SourceMember.objects.get(source=source, user=user)
        return member.permission
    except SourceMember.DoesNotExist:
        return None


def can_user_read_source(user, source):
    """Check if user can read from source"""
    permission = get_user_source_permission(user, source)
    return permission in ['read', 'read_write', 'full_access', 'source_admin']


def can_user_write_source(user, source):
    """Check if user can write to source"""
    permission = get_user_source_permission(user, source)
    return permission in ['read_write', 'full_access', 'source_admin']


def can_user_admin_source(user, source):
    """Check if user has admin access to source"""
    permission = get_user_source_permission(user, source)
    return permission == 'source_admin'