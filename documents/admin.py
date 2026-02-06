from django.contrib import admin
from .models import File, Folder, FileVersion, FavoriteFile, AuditLog, FileTag


@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ['name', 'folder', 'last_modified_at', 'last_modified_by', 'is_deleted']
    list_filter = ['is_deleted', 'last_modified_at', 'created_at']
    search_fields = ['name']
    readonly_fields = ['id', 'created_at']


@admin.register(Folder)
class FolderAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'created_by', 'is_deleted', 'created_at']
    list_filter = ['is_deleted', 'created_at']
    search_fields = ['name']
    readonly_fields = ['id', 'created_at']


@admin.register(FileVersion)
class FileVersionAdmin(admin.ModelAdmin):
    list_display = ['file', 'version_number', 'size', 'content_type', 'uploaded_by', 'uploaded_at', 'is_deleted']
    list_filter = ['is_deleted', 'uploaded_at', 'content_type']
    search_fields = ['file__name']
    readonly_fields = ['id', 'uploaded_at']


@admin.register(FavoriteFile)
class FavoriteFileAdmin(admin.ModelAdmin):
    list_display = ['user', 'file', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'file__name']
    readonly_fields = ['id', 'created_at']


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['actor', 'action', 'entity_type', 'entity_id', 'created_at']
    list_filter = ['action', 'entity_type', 'created_at']
    search_fields = ['actor__username', 'action']
    readonly_fields = ['id', 'created_at']


@admin.register(FileTag)
class FileTagAdmin(admin.ModelAdmin):
    list_display = ['name', 'file', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'file__name']
    readonly_fields = ['id', 'created_at']
