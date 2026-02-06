from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.conf import settings
from django.core.validators import validate_email
from django.core.exceptions import ValidationError


def check_email_validity(email):
    try:
        validate_email(email)
        return True
    except ValidationError:
        raise ValidationError("Invalid email address")


def SendVerificationEmail(to_email, username, verification_link):
    try:
        check_email_validity(to_email)
        message = render_to_string(
            "verification_email.html",
            {
                "username": username,
                "verification_link": verification_link,
            },
        )

        email_message = EmailMessage(
            "Welcome to DocuSwift - Verify Your Account",
            message,
            settings.DEFAULT_FROM_EMAIL,
            [to_email],
        )
        email_message.content_subtype = "html"
        email_message.send()
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False