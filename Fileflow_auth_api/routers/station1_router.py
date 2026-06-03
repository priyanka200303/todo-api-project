import os
import shutil

from fastapi import APIRouter
from fastapi import Depends
from fastapi import File
from fastapi import UploadFile
from fastapi import Request

from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from database import get_db

from models import FileRecord
from models import User

from dependencies import station1_required


router = APIRouter(
    tags=["Station1"]
)

templates = Jinja2Templates(
    directory="templates"
)

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# ==========================================
# STATION1 PAGE
# ==========================================

@router.get("/station1")
async def station1_page(
    request: Request
):

    return templates.TemplateResponse(
        request=request,
        name="station1.html"
    )


# ==========================================
# UPLOAD FILE
# ==========================================

@router.post("/upload")
async def upload_file(

    file: UploadFile = File(...),

    db: Session = Depends(
        get_db
    ),

    current_user: User = Depends(
        station1_required
    )

):

    filepath = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(
        filepath,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    count = db.query(
        FileRecord
    ).count()

    batch_no = (
        f"B{count + 1:03d}"
    )

    new_file = FileRecord(

        batch_no=batch_no,

        filename=file.filename,

        status="pending",

        uploaded_by=
        current_user.username
    )

    db.add(new_file)

    db.commit()

    db.refresh(new_file)

    return {

        "message":
        "File uploaded successfully",

        "batch_no":
        batch_no,

        "uploaded_by":
        current_user.username,

        "uploaded_at":
        new_file.uploaded_at
    }


# ==========================================
# VIEW FILES
# ==========================================

from dependencies import authenticated_user

@router.get("/files")
def get_files(
    db: Session = Depends(get_db),
    current_user: User = Depends(authenticated_user)
):

    files = db.query(
        FileRecord
    ).all()

    result = []

    for file in files:

        result.append({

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

            "modified_filename":
            file.modified_filename,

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
        })

    return result


# ==========================================
# MY PROFILE
# ==========================================

@router.get("/station1/profile")
def station1_profile(

    current_user: User = Depends(
        station1_required
    )

):

    return {

        "username":
        current_user.username,

        "role":
        current_user.role
    }