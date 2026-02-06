from django.urls import path
from documents.apis.trash import (
    TrashListAPIView,
    PurgeFileAPIView,
    PurgeFolderAPIView,

)

urlpatterns = [
    path("trash/", TrashListAPIView.as_view()),
    path("trash/files/<uuid:file_id>/purge/", PurgeFileAPIView.as_view()),
    path("trash/folders/<uuid:folder_id>/purge/", PurgeFolderAPIView.as_view())
]