from django.contrib.auth.models import User
from django.db import models
import uuid
from django.utils import timezone

class UserProfile(models.Model):
    USER = 'user'
    ADMIN = 'admin'
    ROLE_CHOICES = [
        ('user', 'User'),
        ('admin', 'Admin'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    employee_code = models.CharField(max_length=50, blank=True, null=True)
    mfa_enabled = models.BooleanField(default=False)
    confirmation_status = models.CharField(max_length=20, choices=[('confirmed', 'Confirmed'), ('unconfirmed', 'Unconfirmed')], default='unconfirmed')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    is_enabled = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} Profile"


class SourceTag(models.Model):
    name = models.CharField(max_length=255)
    background_color = models.CharField(max_length=7, default='#3B4A6B')
    source = models.ForeignKey('Source', on_delete=models.CASCADE, related_name='source_tags')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        unique_together = ['name', 'source']


class Source(models.Model):
    DOC_SUMMARY_CHOICES = [
        ('on_demand', 'On Demand'),
        ('disable', 'Disable'),
    ]
    
    PERMISSION_CHOICES = [
        ('read', 'Read'),
        ('read_write', 'Read And Write'),
        ('full_access', 'Full Access'),
        ('source_admin', 'Source Admin'),
    ]
    
    CONFIRMATION_STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('unconfirmed', 'Unconfirmed'),
    ]
    
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    default_access = models.BooleanField(default=True)
    doc_summary = models.CharField(max_length=20, choices=DOC_SUMMARY_CHOICES, default='on_demand')
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_sources')
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at']


class SourceMember(models.Model):
    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='source_memberships')
    group = models.ForeignKey('Group', on_delete=models.CASCADE, null=True, blank=True, related_name='source_memberships')
    permission = models.CharField(max_length=20, choices=Source.PERMISSION_CHOICES, default='read')
    confirmation_status = models.CharField(max_length=20, choices=Source.CONFIRMATION_STATUS_CHOICES, default='unconfirmed')
    status = models.BooleanField(default=True)
    added_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['source', 'user']


class Group(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_groups')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    members = models.ManyToManyField(User, related_name='user_groups', blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class Role(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    users = models.ManyToManyField(User, related_name="roles", blank=True)

    def __str__(self):
        return self.name


class Invitation(models.Model):
    email = models.EmailField()
    token = models.UUIDField(default=uuid.uuid4, unique=True)
    invited_by = models.ForeignKey(
        User,
        null=True,
        on_delete=models.SET_NULL,
        related_name="sent_invitations",
    )
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def is_valid(self):
        return self.expires_at > timezone.now()

    def __str__(self):
        return f"Invite {self.email}"
