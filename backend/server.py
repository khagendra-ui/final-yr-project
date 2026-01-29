"""Compatibility shim: `server.py` was moved to `backend/src/server.py`.
This shim redirects imports so existing code that imports `backend.server` or runs
`uvicorn server:app` keeps working. It replaces the current module object in
`sys.modules` with the real module so assignments to module-level variables
and middleware state are reflected correctly.
"""

import importlib
import sys

# Try package-relative import first (when used as `import backend.server`)
_src = None
try:
    _src = importlib.import_module('.src.server', package='backend')
except Exception:
    # Fallback when running as top-level module (e.g., `uvicorn server:app` with WORKDIR=backend)
    _src = importlib.import_module('src.server')

# Replace this module entry in sys.modules with the real module so callers get the actual module object.
sys.modules[__name__] = _src

# Optionally expose common names for introspection (not strictly necessary)
# e.g., app is available as usual: `from backend.server import app` will work because sys.modules was swapped.
