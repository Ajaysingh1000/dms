from django.urls import path
from documents.apis.files import (
    UploadFileAPIView,
    ViewFileAPIView,
    DownloadFileAPIView,
    DeleteFileAPIView,
    MoveFileAPIView,
    RenameFileAPIView,
    UploadNewVersionAPIView,
    SetCurrentVersionAPIView,
    ListFileVersionsAPIView,
    ViewFileVersionAPIView,
    DownloadFileVersionAPIView,
    DeleteFileVersionAPIView,
    AddFileMetaTagValueAPIView,
    UpdateFileMetaTagValueAPIView,
    DeleteFileMetaTagValueAPIView,
    ListFileMetaTagsAPIView
)

urlpatterns = [
    path("files/upload/", UploadFileAPIView.as_view()),
    path("files/<uuid:file_id>/view/", ViewFileAPIView.as_view()),
    path("files/<uuid:file_id>/download/", DownloadFileAPIView.as_view()),
    path("files/<uuid:file_id>/delete/", DeleteFileAPIView.as_view()),
    path("files/<uuid:file_id>/rename/", RenameFileAPIView.as_view()),
    path("files/<uuid:file_id>/move/", MoveFileAPIView.as_view()),
    path("files/<uuid:file_id>/versions/upload/", UploadNewVersionAPIView.as_view()),
    path("files/<uuid:file_id>/versions/<uuid:version_id>/set-current/", SetCurrentVersionAPIView.as_view()),
    path("files/<uuid:file_id>/versions/",ListFileVersionsAPIView.as_view()),
    path("files/<uuid:file_id>/versions/<uuid:version_id>/view/",ViewFileVersionAPIView.as_view()),
    path("files/<uuid:file_id>/versions/<uuid:version_id>/download/",DownloadFileVersionAPIView.as_view()),
    path("files/<uuid:file_id>/versions/<uuid:version_id>/delete/",DeleteFileVersionAPIView.as_view()),
    path("files/<uuid:file_id>/meta-tags/", AddFileMetaTagValueAPIView.as_view()),
    path("files/<uuid:file_id>/meta-tags/<uuid:meta_tag_id>/", UpdateFileMetaTagValueAPIView.as_view()),
    path("files/<uuid:file_id>/meta-tags/<uuid:meta_tag_id>/delete/", DeleteFileMetaTagValueAPIView.as_view()),
    path("files/<uuid:file_id>/meta-tags/list/", ListFileMetaTagsAPIView.as_view())
]