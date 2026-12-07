from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class UpdateProfileRequest(BaseModel):
    # model_config = ConfigDict(extra = "forbid") # Rejects any unknown fields with a 403 code
    full_name: str | None = None
    email: str | None = None

    # Vulnerable field
    is_admin: bool | None = None