from __future__ import annotations

import uuid

from sqlalchemy import (
    Boolean,
    Enum,
    String,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.database.mixins import TimestampMixin
from app.llm.types import Provider
from app.modules.model_registry.enums import (
    ModelCapability,
    ModelStatus,
)


class ModelRegistry(Base, TimestampMixin):
    """
    Stores metadata about every discovered model across all providers.

    This registry acts as the source of truth for model capabilities
    and routing decisions.
    """

    __tablename__ = "model_registry"

    __table_args__ = (
        UniqueConstraint(
            "provider",
            "model_name",
            name="uq_provider_model",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    provider: Mapped[Provider] = mapped_column(
        Enum(Provider, name="provider_enum"),
        nullable=False,
        index=True,
    )

    model_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )

    capability: Mapped[ModelCapability] = mapped_column(
        Enum(ModelCapability, name="model_capability_enum"),
        nullable=False,
        default=ModelCapability.UNKNOWN,
    )

    status: Mapped[ModelStatus] = mapped_column(
        Enum(ModelStatus, name="model_status_enum"),
        nullable=False,
        default=ModelStatus.UNVERIFIED,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )