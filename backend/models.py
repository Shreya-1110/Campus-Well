
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    CheckConstraint,
    func
)

from database import Base


class User(Base):

    __tablename__ = "users"

    # Primary key
    id = Column(Integer, primary_key=True, index=True)

    # Basic user information
    full_name = Column(String(120), nullable=False)

    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    # Store hashed passwords, never plain passwords
    password_hash = Column(String(255), nullable=False)

    # User role
    role = Column(
        String(20),
        nullable=False,
        default="student"
    )

    # Account status
    is_active = Column(Boolean, default=True, nullable=False)

    # Account creation timestamp
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Restrict users to valid roles
    __table_args__ = (
        CheckConstraint(
            "role IN ('student', 'counsellor', 'admin')",
            name="valid_user_role"
        ),
    )

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email}, role={self.role})>"
