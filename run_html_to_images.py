import os
import sys
import faulthandler
from datetime import datetime

# Ensure repo root is on sys.path when running from elsewhere
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

_HERE = os.path.dirname(os.path.abspath(__file__))
_VENV_SITE = os.path.join(_HERE, ".venv", "Lib", "site-packages")
if os.path.isdir(_VENV_SITE) and _VENV_SITE not in sys.path:
    # Allow running without explicitly activating the venv.
    sys.path.insert(0, _VENV_SITE)

try:
    os.makedirs(os.path.join(_HERE, "logs"), exist_ok=True)
    _fh_path = os.path.join(_HERE, "logs", f"html_to_images_faulthandler_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
    with open(_fh_path, "w", encoding="utf-8") as _fh:
        faulthandler.enable(file=_fh, all_threads=True)
except Exception:
    pass

from task.html_parse_images import main


if __name__ == "__main__":
    raise SystemExit(main())
