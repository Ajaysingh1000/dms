from django.urls import path
from documents.apis.favorites import (
    MarkFavoriteAPIView,
    UnmarkFavoriteAPIView,
    FavoriteListAPIView,
)

urlpatterns = [
    path("favorites/", FavoriteListAPIView.as_view()),
    path("favorites/<uuid:file_id>/", MarkFavoriteAPIView.as_view()),
    path("favorites/<uuid:file_id>/remove/", UnmarkFavoriteAPIView.as_view()),
]
