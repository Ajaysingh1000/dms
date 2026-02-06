from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from documents.models import AuditLog


class AuditLogListAPIView(APIView):
    """
    GET → List audit logs (filterable)
    """

    def get(self, request):
        entity_type = request.query_params.get("entity_type")
        entity_id = request.query_params.get("entity_id")

        qs = AuditLog.objects.all()

        if entity_type:
            qs = qs.filter(entity_type=entity_type)

        if entity_id:
            qs = qs.filter(entity_id=entity_id)

        data = [
            {
                "id": log.id,
                "actor": log.actor.username if log.actor else None,
                "action": log.action,
                "entity_type": log.entity_type,
                "entity_id": log.entity_id,
                "metadata": log.metadata,
                "created_at": log.created_at,
            }
            for log in qs[:200]  # safety cap
        ]

        return Response(data, status=status.HTTP_200_OK)
