from pydantic import BaseModel
from typing import List
from typing import Optional

#AUTH SCHEMAS
class RegisterRequest(BaseModel):
    username: str
    password: str
    role: str

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type:str
    role: str
    username:str

#FILE MODIFICATION SCHEMAS
class ModificationRequest(BaseModel):
    change_type: str
    location:str
    old_value:str
    new_value:str
    remark:str

class SaveFileRequest(BaseModel):
    rows: list
    remark: str

#FILE RESPONSE SCHEMAS
class FileResponse(BaseModel):
    id: int

    batch_no: str

    filename: str

    status: str

    modified_filename: Optional[str]

    remark: Optional[str]

    uploaded_by: Optional[str]

    uploaded_at: Optional[str]

    modified_by: Optional[str]

    modified_at: Optional[str]

    accepted_by: Optional[str]

    accepted_at: Optional[str]

    rejected_by: Optional[str]

    rejected_at: Optional[str]

#CHANGE HISTORY RESPONSE
class ChangeResponse(BaseModel):

    id: int

    change_type: str

    location: str

    old_value: str

    new_value: str

    remark: Optional[str]

    modified_by: Optional[str]

    modified_at: Optional[str]