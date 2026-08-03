from datetime import date
from sqlalchemy import select
from .database import Base, SessionLocal, engine
from .models import Club, Player, Season, Team, User, UserRole
from .security import hash_password


def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        user = db.scalar(select(User).where(User.email == "admin@volleyos.local"))
        if not user:
            db.add(User(
                email="admin@volleyos.local",
                full_name="Administrador VolleyOS",
                password_hash=hash_password("Volley2026!"),
                role=UserRole.admin,
            ))
        club = db.scalar(select(Club).where(Club.name == "Palma Esports"))
        if not club:
            club = Club(name="Palma Esports", city="Palma")
            db.add(club); db.flush()
        senior = db.scalar(select(Team).where(Team.name == "Sénior Femenino"))
        if not senior:
            senior = Team(name="Sénior Femenino", category="Sénior", club_id=club.id)
            db.add(senior); db.flush()
        juvenil = db.scalar(select(Team).where(Team.name == "Juvenil Femenino"))
        if not juvenil:
            juvenil = Team(name="Juvenil Femenino", category="Juvenil", club_id=club.id)
            db.add(juvenil); db.flush()
        if not db.scalar(select(Season).where(Season.name == "2026/27")):
            db.add(Season(name="2026/27", starts_on=date(2026, 9, 1), ends_on=date(2027, 4, 30), is_active=True))
        if not db.scalar(select(Player)):
            db.add_all([
                Player(full_name="Ana Martínez", position="Central", shirt_number=8, team_id=senior.id),
                Player(full_name="María López", position="Receptora", shirt_number=11, team_id=senior.id),
                Player(full_name="Laura Sánchez", position="Opuesta", shirt_number=4, team_id=juvenil.id),
            ])
        db.commit()
        print("Seed completed. Login: admin@volleyos.local / Volley2026!")
    finally:
        db.close()


if __name__ == "__main__":
    run()
