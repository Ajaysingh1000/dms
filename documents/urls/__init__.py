from django.urls import path, include

urlpatterns = [
    path("", include("documents.urls.files")),
    path("", include("documents.urls.folders")),
    path("", include("documents.urls.trash")),
    path("", include("documents.urls.restore")),
    path("",include("documents.urls.listing")),
    path("",include("documents.urls.favorites")),
    path("",include("documents.urls.audit_logs")),
    path("",include("documents.urls.tags")),
    path("",include("documents.urls.search")),
    path("", include("documents.urls.file_share")),
    path("", include("documents.urls.meta_tag")),
]
