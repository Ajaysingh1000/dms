from django.urls import path
from documents.apis.folders import (
    CreateFolderAPIView,
    RenameFolderAPIView,
    DeleteFolderAPIView,
    FolderViewAPIView,

)

urlpatterns = [
    path("folders/", CreateFolderAPIView.as_view()),
    path("folders/<uuid:folder_id>/rename/", RenameFolderAPIView.as_view()),
    path("folders/<uuid:folder_id>/delete/", DeleteFolderAPIView.as_view()),
    path("folder-view/", FolderViewAPIView.as_view())
]