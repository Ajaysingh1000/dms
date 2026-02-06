from django.urls import path
from documents.apis.tags import (
    AddTagAPIVIew,
    RemoveTagAPIView,
    ListTagsAPIView
)

urlpatterns = [
    path("files/tags/<uuid:file_id>/", ListTagsAPIView.as_view()),
    path("files/tags/<uuid:file_id>/add/", AddTagAPIVIew.as_view()),
    path("files/tags/<uuid:file_id>/remove/", RemoveTagAPIView.as_view())
]