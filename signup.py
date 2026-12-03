from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator


class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_@]+$")
    email: EmailStr
    age: int = Field(..., ge=0)

    @field_validator("username")
    @classmethod
    def username_must_not_contain_spaces(cls, v: str) -> str:
        if " " in v:
            raise ValueError("username must not contain spaces!")
        return v


app = FastAPI()


@app.post("/user")
async def login(user: User):
    return user