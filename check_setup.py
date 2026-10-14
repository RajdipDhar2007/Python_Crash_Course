"""Checks that the Python version and all packages in requirements.txt are available.

Run with the same Python you installed the packages into, for example:
    py -3.13 check_setup.py
"""

import importlib
import sys

PACKAGES = {
    "pygame": "pygame",
    "matplotlib": "matplotlib",
    "plotly": "plotly",
    "pandas": "pandas",
    "requests": "requests",
    "pytest": "pytest",
    "Django": "django",
    "django-bootstrap5": "django_bootstrap5",
    "platformshconfig": "platformshconfig",
}

print(f"Python {sys.version.split()[0]}  ({sys.executable})")
if sys.version_info < (3, 10):
    print("  WARNING: Python 3.10 or newer is required (3.13 recommended).")

missing = []
for pip_name, module_name in PACKAGES.items():
    try:
        module = importlib.import_module(module_name)
        version = getattr(module, "__version__", None)
        if version is None and module_name == "django":
            version = module.get_version()
        print(f"  OK       {pip_name:<20} {version or ''}")
    except Exception:
        print(f"  MISSING  {pip_name}")
        missing.append(pip_name)

if missing:
    print("\nSome packages are missing. Install them with:")
    print(f'    "{sys.executable}" -m pip install -r requirements.txt')
else:
    print("\nEverything is installed. You're ready to run every program.")
