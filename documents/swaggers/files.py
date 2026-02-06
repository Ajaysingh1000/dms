from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status

upload_file_schema = swagger_auto_schema(
    operation_summary="Upload a new file",
    operation_description="""
    Uploads a new file.

    - Creates version v1
    - v1 is set as current version
    - File names must be unique within the same folder
    - Case-sensitive
    - If file already exists, return 409 with option to upload as new version
    """,
    manual_parameters=[
        openapi.Parameter(
            name="file",
            in_=openapi.IN_FORM,
            type=openapi.TYPE_FILE,
            required=True,
            description="File to upload",
        ),
        openapi.Parameter(
            name="folder_id",
            in_=openapi.IN_FORM,
            type=openapi.TYPE_STRING,
            format="uuid",
            required=False,
            description="Target folder ID (optional)",
        ),
        openapi.Parameter(
            name="source_id",
            in_=openapi.IN_FORM,
            type=openapi.TYPE_INTEGER,
            format="int",
            required=False,
            description="Source ID(required if folder_id is not provided)"
        )
    ],
    consumes=["multipart/form-data"],
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="File uploaded successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "file_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "version_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "version_number": openapi.Schema(type=openapi.TYPE_INTEGER),
                    "current_version": openapi.Schema(type=openapi.TYPE_BOOLEAN),
                    "name": openapi.Schema(type=openapi.TYPE_STRING),
                    "created_at": openapi.Schema(
                        type=openapi.TYPE_STRING, format="date-time"
                    ),
                },
            ),
            examples={
                "application/json": {
                    "file_id": "uuid",
                    "version_id": "uuid",
                    "version_number": 1,
                    "current_version": True,
                    "name": "Invoice.pdf",
                    "created_at": "2025-01-15T10:00:00Z",
                }
            },
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Bad request",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "error": "File name is required",
                }
            },
        ),
        status.HTTP_409_CONFLICT: openapi.Response(
            description="Conflict",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "error": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "error": "The file name already exists in the selected location.",
                    "file_id": "uuid",
                    "action": "UPLOAD_AS_VERSION"
                }
            },
        ),
    },
)


upload_new_version_schema = swagger_auto_schema(
    operation_summary="Upload new file version",
    operation_description="""
    Uploads a new version of an existing file.
    """,
    manual_parameters=[
        openapi.Parameter(
            name="file",
            in_=openapi.IN_FORM,
            type=openapi.TYPE_FILE,
            required=True,
            description="New version file",
        ),
    ],
    consumes=["multipart/form-data"],
    responses={
        status.HTTP_201_CREATED: openapi.Response(
            description="New version uploaded",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "version_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "version_number": openapi.Schema(type=openapi.TYPE_INTEGER),
                    "is_current": openapi.Schema(type=openapi.TYPE_BOOLEAN),
                },
            ),
            examples={
                "application/json": {
                    "version_id": "uuid",
                    "version_number": 2,
                    "is_current": False,
                }
            },
        ),
    },
)

list_file_versions_schema = swagger_auto_schema(
    operation_summary="List file versions",
    operation_description="Returns all versions of a file.",
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="List of file versions",
            schema=openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        "version_id": openapi.Schema(type=openapi.TYPE_STRING),
                        "version_number": openapi.Schema(type=openapi.TYPE_INTEGER),
                        "uploaded_at": openapi.Schema(
                            type=openapi.TYPE_STRING, format="date-time"
                        ),
                        "is_current": openapi.Schema(type=openapi.TYPE_BOOLEAN),
                    },
                ),
            ),
            examples={
                "application/json": [
                    {
                        "version_id": "uuid",
                        "version_number": 1,
                        "uploaded_at": "2025-01-10T09:00:00Z",
                        "is_current": False
                    },
                    {
                        "version_id": "uuid",
                        "version_number": 2,
                        "uploaded_at": "2025-01-15T10:30:00Z",
                        "is_current": True
                    }
                ]
            },
        ),
    },
)

set_current_version_schema = swagger_auto_schema(
    operation_summary="Set current version",
    operation_description="Sets a specific version as the current version.",
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
        openapi.Parameter(
            "version_id",
            openapi.IN_PATH,
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="Current version updated",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "current_version_id": openapi.Schema(
                        type=openapi.TYPE_STRING, format="uuid"
                    )
                },
            ),
            examples={
                "application/json": {
                    "current_version_id": "uuid"
                }
            },
        ),
    },
)


view_file_schema = swagger_auto_schema(
    operation_summary="View file (current version)",
    operation_description="""
    Streams the current version of the file for in-browser viewing
    when supported by the browser.

    Response behavior:
    - Content-Disposition: inline
    - Browser may render the file (PDF, image, text)
    - Falls back to download if unsupported
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="File streamed for viewing",
            schema=openapi.Schema(
                type=openapi.TYPE_STRING,
                format="binary"
            ),
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found",
        ),
    },
)


download_file_schema = swagger_auto_schema(
    operation_summary="Download file (current version)",
    operation_description="""
    Forces download of the current version of the file.

    Response behavior:
    - Content-Disposition: attachment
    - Browser always downloads the file
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="File downloaded",
            schema=openapi.Schema(
                type=openapi.TYPE_STRING,
                format="binary"
            ),
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found",
        ),
    },
)


view_file_version_schema = swagger_auto_schema(
    operation_summary="View file version",
    operation_description="""
    Streams a specific version of a file for in-browser viewing
    when supported.

    Response behavior:
    - Content-Disposition: inline
    - Browser attempts to render the file (PDF, image, text)
    - Falls back to download if unsupported
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
        openapi.Parameter(
            "version_id",
            openapi.IN_PATH,
            description="ID of the file version",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="File version streamed for viewing",
            schema=openapi.Schema(
                type=openapi.TYPE_STRING,
                format="binary"
            ),
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File or version not found",
        ),
    },
)

download_file_version_schema = swagger_auto_schema(
    operation_summary="Download file version",
    operation_description="""
    Forces download of a specific version of a file.

    Response behavior:
    - Content-Disposition: attachment
    - Browser always downloads the file
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
        openapi.Parameter(
            "version_id",
            openapi.IN_PATH,
            description="ID of the file version",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="File version downloaded",
            schema=openapi.Schema(
                type=openapi.TYPE_STRING,
                format="binary"
            ),
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File or version not found",
        ),
    },
)

move_file_schema = swagger_auto_schema(
    operation_summary="Move file to another folder",
    operation_description="""
    Moves a file to a different folder or to the root.

    - Passing null as folder_id moves file to root
    - Updates file's last_modified_at
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            "folder_id": openapi.Schema(
                type=openapi.TYPE_STRING,
                format="uuid",
                nullable=True,
                description="Target folder ID (null for root)",
            )
        },
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="File moved successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "file_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "folder_id": openapi.Schema(
                        type=openapi.TYPE_STRING, format="uuid", nullable=True
                    ),
                },
            ),
            examples={
                "application/json": {
                    "file_id": "uuid",
                    "folder_id": "uuid"
                }
            },
        ),
    },
)

rename_file_schema = swagger_auto_schema(
    operation_summary="Rename file",
    operation_description="""
    Renames an existing file.

    - Only file name is changed
    - last_modified_at is updated
    - File name must be unique within the same folder
    - Case-sensitive
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["name"],
        properties={
            "name": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="New file name",
            )
        },
    ),
    responses={
        status.HTTP_200_OK: openapi.Response(
            description="File renamed successfully",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "file_id": openapi.Schema(type=openapi.TYPE_STRING, format="uuid"),
                    "name": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
            examples={
                "application/json": {
                    "file_id": "uuid",
                    "name": "Updated_Report.pdf"
                }
            },
        ),
        status.HTTP_409_CONFLICT: openapi.Response(
            description="File with the same name already exists in the folder",
            examples={
                "application/json": {
                    "error": "The file name already exists in the selected location."
                }
            },
        ),
    },
)

delete_file_schema = swagger_auto_schema(
    operation_summary="Delete file (move to trash)",
    operation_description="""
    Soft deletes a file.

    - File is moved to trash
    - All versions are also soft deleted
    - File can be restored later
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="File moved to trash"
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File not found"
        ),
    },
)

delete_file_version_schema = swagger_auto_schema(
    operation_summary="Delete file version",
    operation_description="""
    Deletes a specific version of a file.

    - Version is removed from the file
    - Current version cannot be deleted
    """,
    manual_parameters=[
        openapi.Parameter(
            "file_id",
            openapi.IN_PATH,
            description="ID of the file",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
        openapi.Parameter(
            "version_id",
            openapi.IN_PATH,
            description="ID of the file version",
            type=openapi.TYPE_STRING,
            format="uuid",
            required=True,
        ),
    ],
    responses={
        status.HTTP_204_NO_CONTENT: openapi.Response(
            description="File version deleted"
        ),
        status.HTTP_400_BAD_REQUEST: openapi.Response(
            description="Cannot delete current version",
            examples={
                "application/json": {
                    "error": "Current version cannot be deleted"
                }
            },
        ),
        status.HTTP_404_NOT_FOUND: openapi.Response(
            description="File or version not found"
        ),
    },
)

add_file_meta_tag_schema = swagger_auto_schema(
    operation_summary="Add meta-tag value to file",
    operation_description="""
    Attach a meta-tag value to a file.

    - Value allows letters, numbers, hyphens, underscores
    - One value per meta-tag per file
    """,
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["meta_tag_id", "value"],
        properties={
            "meta_tag_id": openapi.Schema(
                type=openapi.TYPE_STRING,
                format="uuid",
                description="Meta-tag ID"
            ),
            "value": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="Meta-tag value"
            ),
        },
    ),
    responses={
        201: openapi.Response(
            description="Meta-tag value added",
            examples={
                "application/json": {
                    "meta_tag": {
                        "name": "Invoice Number",
                    },
                    "value": "INV-2025_001"
                }
            }
        ),
        400: openapi.Response(description="Invalid input"),
    }
)


update_file_meta_tag_schema = swagger_auto_schema(
    operation_summary="Update meta-tag value",
    operation_description="Update value of an existing meta-tag on a file.",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["value"],
        properties={
            "value": openapi.Schema(
                type=openapi.TYPE_STRING,
                description="Updated value"
            ),
        },
    ),
    responses={
        200: openapi.Response(description="Meta-tag value updated"),
        400: openapi.Response(description="Invalid input"),
    }
)

delete_file_meta_tag_schema = swagger_auto_schema(
    operation_summary="Delete meta-tag value",
    operation_description="Remove a meta-tag value from a file.",
    responses={
        204: openapi.Response(description="Meta-tag value deleted"),
        404: openapi.Response(description="Not found"),
    }
)

list_file_meta_tags_schema = swagger_auto_schema(
    operation_summary="List file meta-tags",
    operation_description="""
    List all meta-tags and values attached to a file.
    """,
    responses={
        200: openapi.Response(
            description="Meta-tags for file",
            examples={
                "application/json": [
                    {
                        "meta_tag": {
                            "name": "Invoice Number",
                        },
                        "value": "INV-2025_001"
                    }
                ]
            }
        )
    }
)