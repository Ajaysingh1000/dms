from django.urls import path
from documents.apis.search import (
    FileSearchAPIView,
    MetaTagSearchAPIView
)

urlpatterns = [
    path("search/files/", FileSearchAPIView.as_view()),
    path("search/meta-tags/", MetaTagSearchAPIView.as_view())
]