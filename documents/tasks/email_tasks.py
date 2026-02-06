from celery import shared_task
from documents.services.email_service import send_file_share_email


@shared_task(
    autoretry_for=(Exception,),
    retry_kwargs={"max_retries": 3, "countdown": 30},
)
def send_file_share_email_task(
    to_email,
    file_name,
    share_link,
    expires_at,
):
    send_file_share_email(
        to_email=to_email,
        file_name=file_name,
        share_link=share_link,
        expires_at=expires_at,
    )