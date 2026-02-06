import logging
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

logger = logging.getLogger(__name__)

def send_file_share_email(
    *,
    to_email,
    file_name,
    share_link,
    expires_at,
):
    """
    Sends shared file email using Django SMTP backend (SES).
    """

    expires_text = (
        expires_at.strftime("%d %b %Y, %H:%M UTC")
        if expires_at else "Never"
    )

    subject = f"File shared with you: {file_name}"

    html_body = render_to_string(
        "emails/file_shared.html",
        {
            "file_name": file_name,
            "share_link": share_link,
            "expires_text": expires_text,
        },
    )

    text_body = (
        f"A file has been shared with you.\n\n"
        f"File: {file_name}\n"
        f"Access link: {share_link}\n"
        f"Expires: {expires_text}\n"
    )

    try:
        email = EmailMultiAlternatives(
            subject=subject,
            body=text_body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[to_email],
        )
        email.attach_alternative(html_body, "text/html")
        email.send()
    except Exception as e:
        logger.error(
            "Failed to send share email",
            extra={
                "email": to_email,
                "file": file_name,
                "error": str(e),
            }
        )
