"""The impure edge -- one adapter per port (Structural Seed, AD-4).

``harness_bmadloop.py`` is the AD-3 seam: the one module that may reference
``bmad_loop``. ``notify_file_desktop.py`` is ``NotifyPort``'s sole
implementation (AD-34).

``ProcessPort``/``PosixProcess`` are not here: they live in the shared
``pyforge.core.process``."""

from __future__ import annotations
