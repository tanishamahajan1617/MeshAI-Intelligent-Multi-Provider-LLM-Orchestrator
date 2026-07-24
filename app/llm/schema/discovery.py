from pydantic import BaseModel

from app.llm.types import Provider



class DiscoveredModel(BaseModel):
    model: str
    capabilities: list[str]


class ProviderDiscoveryResult(BaseModel):
    provider: Provider
    models: list[DiscoveredModel]