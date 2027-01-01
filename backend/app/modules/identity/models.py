"""Modele pentru conturi si magazine."""

from sqlalchemy import CheckConstraint, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, validates

from app.core.db import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = (CheckConstraint("role IN ('USER', 'ADMIN')", name="ck_users_role"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    display_name: Mapped[str] = mapped_column(String(100))
    role: Mapped[str] = mapped_column(String(10), default="USER")

    @validates("email")
    def normalize_email(self, key, value):
        # Ana@x.ro si ana@x.ro sunt acelasi cont.
        return value.strip().lower()


class Store(Base):
    __tablename__ = "stores"
    __table_args__ = (
        CheckConstraint(
            "status IN ('PENDING', 'APPROVED', 'REJECTED')", name="ck_stores_status"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    # unique: un singur magazin per proprietar.
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(10), default="PENDING")
    reason: Mapped[str | None] = mapped_column(Text)


class Address(Base):
    __tablename__ = "addresses"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    recipient: Mapped[str] = mapped_column(String(100))
    city: Mapped[str] = mapped_column(String(100))
    line1: Mapped[str] = mapped_column(String(200))
    phone: Mapped[str] = mapped_column(String(30))
