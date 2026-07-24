from fastapi import Depends

from app.modules.model_registry.dependencies import (
    get_model_registry_service,
)
from app.modules.model_registry.service import ModelRegistryService

from .service import CandidateGeneratorService


def get_candidate_generator_service(
    model_registry_service: ModelRegistryService = Depends(
        get_model_registry_service,
    ),
) -> CandidateGeneratorService:
    """
    Returns a request-scoped CandidateGeneratorService.
    """
    return CandidateGeneratorService(
        model_registry_service=model_registry_service,
    )