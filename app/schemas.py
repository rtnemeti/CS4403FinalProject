from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class UpdateProfileRequest(BaseModel):
    full_name: str | None = None
    email: str | None = None

    # Vulnerable field
    is_admin: bool | None = None