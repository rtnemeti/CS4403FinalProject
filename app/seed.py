from .database import Base, SessionLocal, engine
from .models import User
from .models import MedicalCondition
from .models import UserMedicalCondition

Base.metadata.create_all(bind=engine)
db = SessionLocal()

if db.query(User).count() == 0:

    admin = User(
        username="admin",
        password_hash="admin123",
        full_name="System Administrator",
        email="admin@hospital.com",
        is_admin=True
    )

    alice = User(
        username="alice",
        password_hash="password",
        full_name="Alice Johnson",
        email="alice@email.com",
        is_admin=False
    )

    bob = User(
        username="bob",
        password_hash="password",
        full_name="Bob Smith",
        email="bob@email.com",
        is_admin=False
    )

    db.add_all([admin, alice, bob])
    db.commit()

    diabetes = MedicalCondition(
        name="Diabetes",
        description="Type 2 diabetes"
    )

    asthma = MedicalCondition(
        name="Asthma",
        description="Moderate asthma"
    )

    hypertension = MedicalCondition(
        name="Hypertension",
        description="High blood pressure"
    )

    db.add_all([
        diabetes,
        asthma,
        hypertension
    ])

    db.commit()

    alice_link = UserMedicalCondition(
        user_id=2,
        condition_id=1,
        notes="Uses insulin"
    )

    bob_link = UserMedicalCondition(
        user_id=3,
        condition_id=2,
        notes="Carries inhaler"
    )

    admin_link = UserMedicalCondition(
        user_id=1,
        condition_id=3,
        notes="Controlled with medication"
    )

    db.add_all([
        alice_link,
        bob_link,
        admin_link
    ])

    db.commit()

print("Seed data loaded")