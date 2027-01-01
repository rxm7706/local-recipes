"""Build script, the same on unix and Windows. One build serves every platform: the command is written for both."""

import os
import shutil
from pathlib import Path

prefix, share = Path(os.environ["PREFIX"]), Path(os.environ["PREFIX"]) / "share" / "bmad-method-sample-data"
shutil.copytree(".", share / "data", ignore=shutil.ignore_patterns(".git*", "__pycache__", "build_env*", "conda_build*", ".source_info.json"))
shutil.copy(Path(os.environ["RECIPE_DIR"]) / "sample_data.py", share / "sample_data.py")

unix = prefix / "bin" / "bmad-sample-data"
unix.parent.mkdir(exist_ok=True)
unix.write_bytes(b'#!/bin/sh\nexec python "$(dirname "$0")/../share/bmad-method-sample-data/sample_data.py" "$@"\n')
unix.chmod(0o755)
windows = prefix / "Scripts" / "bmad-sample-data.bat"
windows.parent.mkdir(exist_ok=True)
windows.write_bytes(b'@"%~dp0..\\python.exe" "%~dp0..\\share\\bmad-method-sample-data\\sample_data.py" %*\r\n')
