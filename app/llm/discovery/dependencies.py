from fastapi import Depends

from app.common.security.encryption import encryption_service

from app.modules.model_registry.dependencies import (
    get_model_registry_service,
)
from app.modules.model_registry.service import (
    ModelRegistryService,
)

from .service import ModelDiscoveryService


def get_model_discovery_service(
    model_registry_service: ModelRegistryService = Depends(
        get_model_registry_service,
    ),
) -> ModelDiscoveryService:
    """
    Returns a request-scoped ModelDiscoveryService.
    """
    return ModelDiscoveryService(
        encryption_service=encryption_service,
        model_registry_service=model_registry_service,
    )