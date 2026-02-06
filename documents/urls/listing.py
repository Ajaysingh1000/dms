from django.urls import path
from documents.apis.listing import (
    RootFilesAndFoldersAPIView,
    FolderContentsAPIView
)

urlpatterns = [
    path("browse/root/", RootFilesAndFoldersAPIView.as_view()),
    path("browse/folder/<uuid:folder_id>/", FolderContentsAPIView.as_view()),
]