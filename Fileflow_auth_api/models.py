from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime

from datetime import datetime

from database import Base


# ==========================================
# USERS TABLE
# ==========================================

class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String,
        unique=True,
        nullable=False
    )

    password = Column(
        String,
        nullable=False
    )

    role = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


# ==========================================
# FILE MASTER TABLE
# ==========================================

class FileRecord(Base):

    __tablename__ = "files"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    batch_no = Column(
        String,
        unique=True,
        nullable=False
    )

    filename = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        default="pending"
    )

    modified_filename = Column(
        String,
        nullable=True
    )

    remark = Column(
        Text,
        nullable=True
    )

    # ==========================
    # Upload Tracking
    # ==========================

    uploaded_by = Column(
        String,
        nullable=True
    )

    uploaded_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    # ==========================
    # Modification Tracking
    # ==========================

    modified_by = Column(
        String,
        nullable=True
    )

    modified_at = Column(
        DateTime,
        nullable=True
    )

    # ==========================
    # Approval Tracking
    # ==========================

    accepted_by = Column(
        String,
        nullable=True
    )

    accepted_at = Column(
        DateTime,
        nullable=True
    )

    # ==========================
    # Rejection Tracking
    # ==========================

    rejected_by = Column(
        String,
        nullable=True
    )

    rejected_at = Column(
        DateTime,
        nullable=True
    )


# ==========================================
# FILE CHANGE HISTORY TABLE
# ==========================================

class FileChange(Base):

    __tablename__ = "file_changes"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    file_id = Column(
        Integer,
        ForeignKey("files.id"),
        nullable=False
    )

    change_type = Column(
        String,
        nullable=False
    )

    location = Column(
        String,
        nullable=False
    )

    old_value = Column(
        Text,
        nullable=True
    )

    new_value = Column(
        Text,
        nullable=True
    )

    remark = Column(
        Text,
        nullable=True
    )

    modified_by = Column(
        String,
        nullable=True
    )

    modified_at = Column(
        DateTime,
        default=datetime.utcnow
    )