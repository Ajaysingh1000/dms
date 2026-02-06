from django.urls import path
from documents.apis.meta_tag import (
    CreateMetadataKeyAPIView,
    ListMetadataKeysAPIView
)

urlpatterns = [
    path("meta-tags/", CreateMetadataKeyAPIView.as_view()),
    path("meta-tags/list/", ListMetadataKeysAPIView.as_view())
]