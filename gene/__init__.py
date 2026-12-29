"""Expose this checkout's top-level packages under the documented gene namespace."""
from pathlib import Path

# The source tree keeps context/, training/, memory/, etc. beside gene/.
__path__.append(str(Path(__file__).resolve().parent.parent))
