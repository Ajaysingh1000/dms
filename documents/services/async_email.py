def enqueue_send_share_email(**kwargs):
    """
    Sends email asynchronously if Celery is available.
    Falls back to sync send in dev.
    """
    try:
        from documents.tasks.email_tasks import send_file_share_email_task
        send_file_share_email_task.delay(**kwargs)
    except Exception:
        from documents.services.email_service import send_file_share_email
        send_file_share_email(**kwargs)
