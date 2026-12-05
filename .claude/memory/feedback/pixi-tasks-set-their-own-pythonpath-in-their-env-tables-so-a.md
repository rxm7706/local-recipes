---
name: "pixi-tasks-set-their-own-pythonpath-in-their-env-tables-so-a"
description: "Load a measuring pytest plugin into pixi lanes through a .pth file and PYTEST_ADDOPTS, never PYTHONPATH"
metadata:
  type: feedback
---

Pixi tasks set their own PYTHONPATH in their env tables, so a plugin directory passed through PYTHONPATH is dropped. Steward 117.50's dispatched recorder failed to load in all 28 pytest lanes with "Error importing plugin: No module named 'plugin'". **How to apply:** write the plugin's directory into a zz_<name>.pth file in each environment's site-packages, set PYTEST_ADDOPTS="-p <module>" for the lane, keep nested pytest runs out (an env marker the first controller sets, checked against workerinput and the parent pid), and delete the .pth files when the measurement ends.
