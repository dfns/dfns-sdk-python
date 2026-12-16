"""VerifiedAssets domain module."""

from . import types
from .client import VerifiedAssetsClient
from .delegated_client import DelegatedVerifiedAssetsClient

__all__ = ["VerifiedAssetsClient", "DelegatedVerifiedAssetsClient", "types"]
