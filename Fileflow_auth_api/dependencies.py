from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from auth import get_current_user

from models import User

# STATION 1 ACCESS
def station1_required(

    current_user: User = Depends(
        get_current_user
    )

):

    if current_user.role != "station1":

        raise HTTPException(

            status_code=
            status.HTTP_403_FORBIDDEN,

            detail=
            "Only Station1 users can access this resource"
        )

    return current_user

# STATION 2 ACCESS
def station2_required(

    current_user: User = Depends(
        get_current_user
    )

):

    if current_user.role != "station2":

        raise HTTPException(

            status_code=
            status.HTTP_403_FORBIDDEN,

            detail=
            "Only Station2 users can access this resource"
        )

    return current_user

# ANY LOGGED-IN USER
def authenticated_user(

    current_user: User = Depends(
        get_current_user
    )

):

    return current_user