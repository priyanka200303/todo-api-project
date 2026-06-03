from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from sqlalchemy.orm import Session

from database import get_db

from models import User

from schemas import RegisterRequest
from schemas import LoginRequest
from schemas import TokenResponse

from auth import hash_password
from auth import authenticate_user
from auth import create_access_token
from auth import get_current_user


router = APIRouter(
    tags=["Authentication"]
)


# ==========================================
# REGISTER
# ==========================================

@router.post("/register")
def register_user(

    request: RegisterRequest,

    db: Session = Depends(
        get_db
    )

):

    role = request.role.lower()

    if role not in [
        "station1",
        "station2"
    ]:

        raise HTTPException(

            status_code=400,

            detail=
            "Role must be station1 or station2"
        )

    existing_user = db.query(
        User
    ).filter(
        User.username == request.username
    ).first()

    if existing_user:

        raise HTTPException(

            status_code=400,

            detail=
            "Username already exists"
        )

    new_user = User(

        username=request.username,

        password=hash_password(
            request.password
        ),

        role=role
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {

        "message":
        "User registered successfully",

        "username":
        new_user.username,

        "role":
        new_user.role
    }

# LOGIN
@router.post(
    "/login",
    response_model=TokenResponse
)
def login(

    request: LoginRequest,

    db: Session = Depends(
        get_db
    )

):

    user = authenticate_user(

        request.username,

        request.password,

        db
    )

    if not user:

        raise HTTPException(

            status_code=
            status.HTTP_401_UNAUTHORIZED,

            detail=
            "Invalid username or password"
        )

    access_token = create_access_token(

        data={

            "sub":
            user.username,

            "role":
            user.role
        }
    )

    return {

        "access_token":
        access_token,

        "token_type":
        "bearer",

        "role":
        user.role,

        "username":
        user.username
    }


# CURRENT USER

@router.get("/me")
def get_me(

    current_user: User = Depends(
        get_current_user
    )

):

    return {

        "id":
        current_user.id,

        "username":
        current_user.username,

        "role":
        current_user.role,

        "created_at":
        current_user.created_at
    }