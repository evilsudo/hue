"""Dependency resolver."""

import os
from .installer import install


def resolve_deps(path: str):
    # resolves dependencies using the METADATA of a wheel, since at this stage, we're sure that the package is/has been converted to a wheel.
    for i in os.listdir(f"{path}.dist-info/METADATA"):

        install()
