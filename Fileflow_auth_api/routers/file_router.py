import os
import pandas as pd

from fastapi import APIRouter
from fastapi import Depends

from fastapi.responses import FileResponse

from sqlalchemy.orm import Session

from database import get_db

from models import FileRecord
from models import FileChange
from models import User

from dependencies import authenticated_user


router = APIRouter(
    tags=["File Operations"]
)

UPLOAD_FOLDER = "uploads"


# ==========================================
# FILE DATA
# ==========================================

@router.get("/file-data/{file_id}")
def get_file_data(

    file_id: int,

    db: Session = Depends(
        get_db
    ),

    current_user: User = Depends(
        authenticated_user
    )

):

    file = db.query(
        FileRecord
    ).filter(
        FileRecord.id == file_id
    ).first()

    if not file:

        return {
            "error":
            "File not found"
        }

    path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    try:

        if file.filename.lower().endswith(
            ".csv"
        ):

            df = pd.read_csv(
                path
            )

        else:

            df = pd.read_excel(
                path
            )

        return df.fillna(
            ""
        ).to_dict(
            orient="records"
        )

    except Exception as e:

        return {
            "error":
            str(e)
        }


# ==========================================
# FILE CHANGES
# ==========================================

@router.get("/changes/{file_id}")
def get_changes(

    file_id: int,

    db: Session = Depends(
        get_db
    ),

    current_user: User = Depends(
        authenticated_user
    )

):

    changes = db.query(
        FileChange
    ).filter(
        FileChange.file_id == file_id
    ).all()

    result = []

    for change in changes:

        result.append({

            "id":
            change.id,

            "change_type":
            change.change_type,

            "location":
            change.location,

            "old_value":
            change.old_value,

            "new_value":
            change.new_value,

            "remark":
            change.remark,

            "modified_by":
            change.modified_by,

            "modified_at":
            change.modified_at
        })

    return result


# ==========================================
# DOWNLOAD ORIGINAL FILE
# ==========================================

@router.get("/download/{file_id}")
def download_file(
    file_id: int,
    db: Session = Depends(get_db)
):

    file = db.query(
        FileRecord
    ).filter(
        FileRecord.id == file_id
    ).first()

    if not file:

        return {
            "error":
            "File not found"
        }

    path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    if not os.path.exists(path):

        return {
            "error":
            "Physical file not found"
        }

    return FileResponse(
        path,
        filename=file.filename
    )


# ==========================================
# DOWNLOAD MODIFIED FILE
# ==========================================

@router.get("/download-modified/{file_id}")
def download_modified_file(
    file_id: int,
    db: Session = Depends(get_db)
):

    file = db.query(
        FileRecord
    ).filter(
        FileRecord.id == file_id
    ).first()

    if not file:

        return {
            "error":
            "File not found"
        }

    if not file.modified_filename:

        return {
            "error":
            "No modified file available"
        }

    path = os.path.join(
        UPLOAD_FOLDER,
        file.modified_filename
    )

    if not os.path.exists(path):

        return {
            "error":
            "Modified file missing"
        }

    return FileResponse(
        path,
        filename=file.modified_filename
    )


# ==========================================
# FILE DETAILS
# ==========================================

@router.get("/file/{file_id}")
def get_file_details(

    file_id: int,

    db: Session = Depends(
        get_db
    ),

    current_user: User = Depends(
        authenticated_user
    )

):

    file = db.query(
        FileRecord
    ).filter(
        FileRecord.id == file_id
    ).first()

    if not file:

        return {
            "error":
            "File not found"
        }

    return {

        "id":
        file.id,

        "batch_no":
        file.batch_no,

        "filename":
        file.filename,

        "status":
        file.status,

        "remark":
        file.remark,

        "uploaded_by":
        file.uploaded_by,

        "uploaded_at":
        file.uploaded_at,

        "modified_by":
        file.modified_by,

        "modified_at":
        file.modified_at,

        "accepted_by":
        file.accepted_by,

        "accepted_at":
        file.accepted_at,

        "rejected_by":
        file.rejected_by,

        "rejected_at":
        file.rejected_at
    }