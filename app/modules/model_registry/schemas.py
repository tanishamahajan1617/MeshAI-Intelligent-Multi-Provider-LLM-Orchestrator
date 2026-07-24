from pydantic import BaseModel, ConfigDict

from app.llm.types import Provider
from app.modules.model_registry.enums import (
    ModelCapability,
    ModelStatus,
)


class ModelRegistryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    provider: Provider
    model_id: str
    capability: ModelCapability
    status: ModelStatus
    is_active: bool