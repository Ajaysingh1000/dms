from rest_framework.response import Response
from rest_framework import status


def error_response(error_code, error_message, status_code=status.HTTP_400_BAD_REQUEST):
    """Helper function to return standardized error response"""
    return Response(
        {"errorCode": error_code, "errorMessage": error_message},
        status=status_code
    )


def validation_error_response(serializer_errors):
    """Helper function to format serializer validation errors"""
    return error_response("VALIDATION_ERROR", serializer_errors)
