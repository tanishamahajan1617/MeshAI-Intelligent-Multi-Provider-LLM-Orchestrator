from enum import Enum


class ModelCapability(str, Enum):
    UNKNOWN = "unknown"
    CHAT = "chat"
    EMBEDDING = "embedding"
    SPEECH = "speech"
    IMAGE = "image"


class ModelStatus(str, Enum):
    VERIFIED = "verified"
    UNVERIFIED = "unverified"