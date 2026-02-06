from .login_swagger import (
    set_password_swagger,
    login_swagger,
    create_user_swagger,
)

from .roles_swagger import (
    role_list_swagger,
    role_create_swagger,
    role_detail_swagger,
    role_update_swagger,
    role_delete_swagger,
)

from .group_swagger import (
    group_list_create_swagger,
    group_create_swagger,
    group_detail_swagger,
    group_update_swagger,
    group_member_add_swagger,
    group_member_remove_swagger,
)

from .source_swagger import (
    source_list_create_swagger,
    source_create_swagger,
    source_detail_swagger,
    source_update_swagger,
    source_member_add_swagger,
    source_member_remove_swagger,
    source_member_update_swagger,
)

from .source_tag_swagger import (
    source_tag_list_swagger,
    source_tag_create_swagger,
    source_tag_detail_swagger,
    source_tag_update_swagger,
    source_tag_delete_swagger,
)

from .user_profile_swagger import (
    user_profile_list_swagger,
    user_profile_delete_swagger,
    user_profile_update_swagger
)

__all__ = [
    "set_password_swagger",
    "login_swagger",
    "create_user_swagger",
    "role_list_swagger",
    "role_create_swagger",
    "role_detail_swagger",
    "role_update_swagger",
    "role_delete_swagger",
    "group_list_create_swagger",
    "group_create_swagger",
    "group_detail_swagger",
    "group_update_swagger",
    "group_member_add_swagger",
    "group_member_remove_swagger",
    "source_list_create_swagger",
    "source_create_swagger",
    "source_detail_swagger",
    "source_update_swagger",
    "source_member_add_swagger",
    "source_member_remove_swagger",
    "source_member_update_swagger",
    "source_tag_list_swagger",
    "source_tag_create_swagger",
    "source_tag_detail_swagger",
    "source_tag_update_swagger",
    "source_tag_delete_swagger",
    "user_profile_list_swagger",
    "user_profile_delete_swagger",
    "user_profile_update_swagger",
]

