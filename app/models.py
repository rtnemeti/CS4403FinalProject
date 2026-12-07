from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    password_hash = Column(String)
    full_name = Column(String)
    email = Column(String)
    is_admin = Column(Boolean, default=False)

    conditions = relationship(
        "UserMedicalCondition",
        back_populates="user"
    )


class MedicalCondition(Base):
    __tablename__ = "medical_conditions"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)


class UserMedicalCondition(Base):
    __tablename__ = "user_medical_conditions"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    condition_id = Column(
        Integer,
        ForeignKey("medical_conditions.id")
    )

    notes = Column(String)

    user = relationship(
        "User",
        back_populates="conditions"
    )

    condition = relationship(
        "MedicalCondition"
    )