from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from ..database import get_db
from ..dependencies import get_current_user, require_roles
from ..models import Club, Player, Season, Team, User, UserRole
from ..schemas import (
    ClubCreate, ClubOut, DashboardOut, PlayerCreate, PlayerOut,
    SeasonCreate, SeasonOut, TeamCreate, TeamOut,
)

router = APIRouter(tags=["core"])
write_access = require_roles(UserRole.admin, UserRole.director, UserRole.coach)


@router.get("/dashboard", response_model=DashboardOut)
def dashboard(_: User = Depends(get_current_user), db: Session = Depends(get_db)):
    active = db.scalar(select(Season).where(Season.is_active.is_(True)))
    return DashboardOut(
        clubs=db.scalar(select(func.count()).select_from(Club)) or 0,
        teams=db.scalar(select(func.count()).select_from(Team)) or 0,
        players=db.scalar(select(func.count()).select_from(Player)) or 0,
        active_season=active.name if active else None,
        available_players=db.scalar(select(func.count()).select_from(Player).where(Player.status == "Disponible")) or 0,
    )


@router.get("/clubs", response_model=list[ClubOut])
def list_clubs(_: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return list(db.scalars(select(Club).order_by(Club.name)))


@router.post("/clubs", response_model=ClubOut, status_code=201)
def create_club(payload: ClubCreate, _: User = Depends(write_access), db: Session = Depends(get_db)):
    if db.scalar(select(Club).where(Club.name == payload.name)):
        raise HTTPException(409, "Club already exists")
    item = Club(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item


@router.get("/teams", response_model=list[TeamOut])
def list_teams(_: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return list(db.scalars(select(Team).order_by(Team.name)))


@router.post("/teams", response_model=TeamOut, status_code=201)
def create_team(payload: TeamCreate, _: User = Depends(write_access), db: Session = Depends(get_db)):
    if not db.get(Club, payload.club_id):
        raise HTTPException(404, "Club not found")
    item = Team(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item


@router.get("/seasons", response_model=list[SeasonOut])
def list_seasons(_: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return list(db.scalars(select(Season).order_by(Season.starts_on.desc())))


@router.post("/seasons", response_model=SeasonOut, status_code=201)
def create_season(payload: SeasonCreate, _: User = Depends(write_access), db: Session = Depends(get_db)):
    if payload.ends_on <= payload.starts_on:
        raise HTTPException(400, "End date must be after start date")
    if payload.is_active:
        for item in db.scalars(select(Season).where(Season.is_active.is_(True))):
            item.is_active = False
    item = Season(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item


@router.get("/players", response_model=list[PlayerOut])
def list_players(team_id: int | None = None, _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = select(Player).order_by(Player.full_name)
    if team_id:
        query = query.where(Player.team_id == team_id)
    return list(db.scalars(query))


@router.post("/players", response_model=PlayerOut, status_code=201)
def create_player(payload: PlayerCreate, _: User = Depends(write_access), db: Session = Depends(get_db)):
    if not db.get(Team, payload.team_id):
        raise HTTPException(404, "Team not found")
    item = Player(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item


@router.delete("/players/{player_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_player(player_id: int, _: User = Depends(write_access), db: Session = Depends(get_db)):
    item = db.get(Player, player_id)
    if not item:
        raise HTTPException(404, "Player not found")
    db.delete(item); db.commit()
