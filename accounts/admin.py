from django.contrib import admin
from .models import Invitation, Role, Source, SourceMember, Group, SourceTag, UserProfile


@admin.register(SourceTag)
class SourceTagAdmin(admin.ModelAdmin):
    list_display = ['name', 'source', 'background_color', 'created_at']
    list_filter = ['source', 'created_at']
    search_fields = ['name', 'source__name']
    readonly_fields = ['created_at', 'updated_at']


class SourceMemberInline(admin.TabularInline):
    model = SourceMember
    extra = 0
    fields = ['user', 'group', 'permission', 'confirmation_status', 'status']
    autocomplete_fields = ['user', 'group']


@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by', 'default_access', 'doc_summary', 'created_at']
    list_filter = ['default_access', 'doc_summary', 'created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_by', 'created_at']
    inlines = [SourceMemberInline]
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(SourceMember)
class SourceMemberAdmin(admin.ModelAdmin):
    list_display = ['source', 'user', 'group', 'permission', 'confirmation_status', 'status', 'added_at']
    list_filter = ['permission', 'confirmation_status', 'status', 'added_at']
    search_fields = ['source__name', 'user__username', 'user__email']
    autocomplete_fields = ['source', 'user', 'group']


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'description']
    filter_horizontal = ['members']
    readonly_fields = ['created_by', 'created_at', 'updated_at']


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    filter_horizontal = ['users']
    search_fields = ['name']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_code', 'role', 'confirmation_status', 'mfa_enabled', 'is_enabled', 'created_at']
    list_filter = ['role', 'confirmation_status', 'mfa_enabled', 'is_enabled', 'created_at']
    search_fields = ['user__username', 'user__email', 'employee_code']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Invitation)
class InvitationAdmin(admin.ModelAdmin):
    list_display = ["email", "invited_by", "created_at", "expires_at", "is_valid"]
    list_filter = ["created_at", "expires_at"]
    search_fields = ["email"]
    readonly_fields = ["token", "created_at"]
