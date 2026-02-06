from django.urls import path
from documents.apis.restore import (
    RestoreFolderAPIView,
    RestoreFileAPIView,
)

urlpatterns = [
    path("files/<uuid:file_id>/restore/", RestoreFileAPIView.as_view()),
    path("folders/<uuid:folder_id>/restore/", RestoreFolderAPIView.as_view()),
]