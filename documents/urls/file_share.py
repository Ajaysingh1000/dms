from django.urls import path
from documents.apis.file_share import ShareFileAPIView, SharedFileAccessAPIView, RevokeFileShareAPIView

urlpatterns = [
    path("files/<uuid:file_id>/share/",ShareFileAPIView.as_view(),name="share-file"),
    path("shared/<uuid:token>/",SharedFileAccessAPIView.as_view(),name="shared-file-access"),
    path("files/<uuid:file_id>/shares/<uuid:share_id>/revoke/",RevokeFileShareAPIView.as_view(),name="revoke-file-share"),
]
