from documents.services.folder_service import (
    list_root_folders,
    list_child_folders,
)
from documents.services.file_service import (
    list_root_files,
    list_files_in_folder,
)


def get_folder_view(*, folder_id=None):
    """
    Returns folders + files for:
    - root (folder_id=None)
    - a specific folder
    """
    if folder_id:
        folders = list_child_folders(folder_id=folder_id)
        files = list_files_in_folder(folder_id=folder_id)
    else:
        folders = list_root_folders()
        files = list_root_files()

    return folders, files
