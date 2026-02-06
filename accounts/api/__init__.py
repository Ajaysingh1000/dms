from .login import CreateUserView, LoginView, SetPasswordView
from .roles import RoleListCreateView, RoleDetailView
from .group import GroupListCreateView, GroupDetailView, GroupMemberView
from .source import SourceListCreateView, SourceDetailView, SourceMemberView, SourceMemberUpdateView
from .source_tag import SourceTagListCreateView, SourceTagDetailView
from .user_profile import UserProfileListView, UserProfileUpdateDestroyView,UsersAPIView


__all__ = [
    "CreateUserView",
    "LoginView",
    "SetPasswordView",
    "RoleListCreateView",
    "RoleDetailView",
    "GroupListCreateView",
    "GroupDetailView",
    "GroupMemberView",
    "SourceListCreateView",
    "SourceDetailView",
    "SourceMemberView",
    "SourceMemberUpdateView",
    "SourceTagListCreateView",
    "SourceTagDetailView",
    "UserProfileListView",
    "UserProfileUpdateDestroyView",
    "UsersAPIView",
]
