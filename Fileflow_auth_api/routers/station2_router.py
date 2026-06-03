import os
import pandas as pd

from datetime import datetime

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Request

from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from database import get_db

from models import FileRecord
from models import FileChange
from models import User

from schemas import SaveFileRequest

from dependencies import station2_required


router = APIRouter(
    tags=["Station2"]
)
templates = Jinja2Templates(
    directory="templates"
)
UPLOAD_FOLDER = "uploads"

# ==========================================
# STATION2 PAGE
# ==========================================

@router.get("/station2")
async def station2_page(
    request: Request
):

    return templates.TemplateResponse(
        request=request,
        name="station2.html"
    )

# ==========================================
# STATION2 PROFILE
# ==========================================

@router.get("/station2/profile")
def station2_profile(

    current_user: User = Depends(
        station2_required
    )

):

    return {

        "username":
        current_user.username,

        "role":
        current_user.role
    }


# ==========================================
# SAVE MODIFIED FILE
# ==========================================

@router.post("/save-file/{file_id}")
def save_file(

    file_id: int,

    data: SaveFileRequest,

    db: Session = Depends(
        get_db
    ),

    current_user: User = Depends(
        station2_required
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

    original_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    try:

        if file.filename.lower().endswith(
            ".csv"
        ):

            old_df = pd.read_csv(
                original_path
            ).fillna("")

        else:

            old_df = pd.read_excel(
                original_path
            ).fillna("")

    except Exception as e:

        return {
            "error":
            str(e)
        }

    new_df = pd.DataFrame(
        data.rows
    ).fillna("")

    rows = min(
        len(old_df),
        len(new_df)
    )

    cols = min(
        len(old_df.columns),
        len(new_df.columns)
    )

    changes_count = 0

    for r in range(rows):

        for c in range(cols):

            old_value = str(
                old_df.iloc[r, c]
            )

            new_value = str(
                new_df.iloc[r, c]
            )

            if old_value != new_value:

                changes_count += 1

                change = FileChange(

                    file_id=file.id,

                    change_type=
                    "Cell Update",

                    location=
                    f"Row {r+1}, Column {old_df.columns[c]}",

                    old_value=
                    old_value,

                    new_value=
                    new_value,

                    remark=
                    data.remark,

                    modified_by=
                    current_user.username
                )

                db.add(change)

    modified_filename = (

        os.path.splitext(
            file.filename
        )[0]

        +

        "_modified.csv"
    )

    modified_path = os.path.join(
        UPLOAD_FOLDER,
        modified_filename
    )

    new_df.to_csv(
        modified_path,
        index=False
    )

    file.modified_filename = (
        modified_filename
    )

    file.status = (
        "modified"
    )

    file.remark = (
        data.remark
    )

    file.modified_by = (
        current_user.username
    )

    file.modified_at = (
        datetime.utcnow()
    )

    db.commit()

    return {

        "message":
        "File modified successfully",

        "changes":
        changes_count,

        "modified_by":
        current_user.username,

        "modified_at":
        file.modified_at
    }


# ==========================================
# ACCEPT FILE
# ==========================================

@router.post("/accept/{file_id}")
def accept_file(

    file_id: int,

    db: Session = Depends(
        get_db
    ),

    current_user: User = Depends(
        station2_required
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

    file.status = "accepted"

    file.accepted_by = (
        current_user.username
    )

    file.accepted_at = (
        datetime.utcnow()
    )

    db.commit()

    return {

        "message":
        "File accepted",

        "accepted_by":
        current_user.username,

        "accepted_at":
        file.accepted_at
    }


# ==========================================
# REJECT FILE
# ==========================================

@router.post("/reject/{file_id}")
def reject_file(

    file_id: int,

    db: Session = Depends(
        get_db
    ),

    current_user: User = Depends(
        station2_required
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

    file.status = "rejected"

    file.rejected_by = (
        current_user.username
    )

    file.rejected_at = (
        datetime.utcnow()
    )

    db.commit()

    return {

        "message":
        "File rejected",

        "rejected_by":
        current_user.username,

        "rejected_at":
        file.rejected_at
    }

