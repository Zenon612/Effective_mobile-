from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Table
from sqlalchemy.orm import relationship

from app.core.db import Base

user_roles = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("role_id", Integer, ForeignKey("roles.id"), primary_key=True)
)


class User(Base):
    __tablename__ = "users"
    id: int = Column(Integer, primary_key=True)
    email: str = Column(String, unique=True, nullable=False, index=True)
    hashed_password: str = Column(String, nullable=False)
    firstname: str = Column(String, nullable=False)
    lastname: str = Column(String, nullable=False)
    patronymic: str = Column(String, nullable=True)
    is_active: bool = Column(Boolean, nullable=False, default=True)
    created_at: datetime = Column(DateTime, nullable=False, default=datetime.now)
    updated_at: datetime = Column(DateTime, nullable=False, default=datetime.now)

    roles = relationship("Role", secondary=user_roles, back_populates="users")


class Role(Base):
    __tablename__ = "roles"
    id: int = Column(Integer, primary_key=True)
    name: str = Column(String, nullable=False, unique=True)
    description: str = Column(String, nullable=False)

    users = relationship(User, secondary=user_roles, back_populates="roles")

class BusinessElement(Base):
    __tablename__ = "business_elements"
    id: int = Column(Integer, primary_key=True)
    code: str = Column(String, nullable=False, unique=True)
    name: str = Column(String, nullable=False)
    description: str = Column(String, nullable=False)

class AccessRule(Base):
    __tablename__ = "access_rules"
    id: int = Column(Integer, primary_key=True)
    role_id: int = Column(Integer, ForeignKey("roles.id"), nullable=False)
    element_id: int =Column(Integer, ForeignKey("business_elements.id"), nullable=False)
    read: bool = Column(Boolean, nullable=False, default=True)
    read_all: bool = Column(Boolean, nullable=False, default=False)
    create: bool = Column(Boolean, nullable=False, default=True)
    update: bool = Column(Boolean, nullable=False, default=True)
    update_all: bool = Column(Boolean, nullable=False, default=False)
    delete: bool = Column(Boolean, nullable=False, default=True)
    delete_all: bool = Column(Boolean, nullable=False, default=False)

class TokenBlacklist(Base):
    __tablename__ = "token_blacklist"
    jti: str = Column(String, primary_key=True)
    expires_at: datetime = Column(DateTime, nullable=False)