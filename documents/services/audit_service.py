from documents.models import AuditLog

def log_event(*, actor, action, entity_type, entity_id, metadata=None):
    """
    Fire-and-forget audit logging.
    Must NEVER raise.
    """
    try:
        AuditLog.objects.create(
            actor=actor,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            metadata=metadata or {},
        )
    except Exception:
        # Audit must never break business flow
        pass
