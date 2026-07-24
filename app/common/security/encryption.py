from __future__ import annotations

from cryptography.fernet import Fernet

from app.core.settings import settings


class EncryptionService:
    """
    Handles encryption and decryption of sensitive data.
    """

    def __init__(self) -> None:
        self._cipher = Fernet(settings.ENCRYPTION_KEY.encode())

    def encrypt(
        self,
        value: str,
    ) -> bytes:
        """
        Encrypt a string and return encrypted bytes.
        """
        return self._cipher.encrypt(value.encode())

    def decrypt(
        self,
        value: bytes,
    ) -> str:
        """
        Decrypt encrypted bytes and return the original string.
        """
        return self._cipher.decrypt(value).decode()


encryption_service = EncryptionService()