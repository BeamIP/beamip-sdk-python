"""BeamIP proxy API client. Docs: https://beamip.com/api-docs"""

from .client import VERSION as __version__
from .client import BeamIP, BeamIPError

__all__ = ["BeamIP", "BeamIPError", "__version__"]
