from datetime import date
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from .models import UserRole


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class RefreshRequest(BaseModel):
    refresh_token: str


class UserOut(ORMModel):
    id: int
    email: EmailStr
    full_name: str
    role: UserRole
    is_active: bool


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserOut


class ClubCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    city: str = ""


class ClubOut(ORMModel):
    id: int
    name: str
    city: str


class TeamCreate(BaseModel):
    name: str
    category: str
    gender: str = "Femenino"
    club_id: int


class TeamOut(ORMModel):
    id: int
    name: str
    category: str
    gender: str
    club_id: int


class SeasonCreate(BaseModel):
    name: str
    starts_on: date
    ends_on: date
    is_active: bool = False


class SeasonOut(ORMModel):
    id: int
    name: str
    starts_on: date
    ends_on: date
    is_active: bool


class PlayerCreate(BaseModel):
    full_name: str
    position: str
    shirt_number: int | None = None
    status: str = "Disponible"
    team_id: int


class PlayerOut(ORMModel):
    id: int
    full_name: str
    position: str
    shirt_number: int | None
    status: str
    team_id: int


class DashboardOut(BaseModel):
    clubs: int
    teams: int
    players: int
    active_season: str | None
    available_players: int
