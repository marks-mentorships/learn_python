import platform
import sys
from pathlib import Path

import pandas

PYTHON_PATH = str(Path(sys.executable).parent / "python")
PYTHON_VERSION = platform.python_version()
PANDAS_VERSION = pandas.__version__
