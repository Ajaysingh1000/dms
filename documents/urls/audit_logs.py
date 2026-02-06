from django.urls import path
from documents.apis.audit_logs import (
    AuditLogListAPIView

)

urlpatterns = [
    path("audit_logs/", AuditLogListAPIView.as_view()),
]