#!/usr/bin/env python
# Licensed under a 3-clause BSD style license - see LICENSE.rst

import os
import sys
import sysconfig

import numpy as np
from setuptools import Extension, setup

BEFORE_PYTHON_315 = sys.version_info < (3, 15, 0, "final", 0)
WITH_LIMITED_API = sys.version_info >= (3, 12, 0, "final", 0) and not (
    BEFORE_PYTHON_315 and bool(sysconfig.get_config_var("Py_GIL_DISABLED"))
)

cfg = {
    "sources": [os.path.join("synphot", "src", "synphot_utils.c")],
    "include_dirs": [np.get_include(), os.path.join("synphot", "include")],
    "define_macros": [("NUMPY", "1")],
    "libraries": [],
    "extra_compile_args": [],
}
SETUPTOOLS_OPTIONS = {}
if WITH_LIMITED_API:
    cfg["define_macros"].append(
        (
            "Py_LIMITED_API",
            0x030C0000  # PY_VERSION_HEX for 3.12
            if BEFORE_PYTHON_315
            else 0x030F0000,  # PY_VERSION_HEX for 3.15
        )
    )
    cfg["py_limited_api"] = True
    SETUPTOOLS_OPTIONS["bdist_wheel"] = {"py_limited_api": "cp312" if BEFORE_PYTHON_315 else "cp315"}

setup(ext_modules=[Extension("synphot.synphot_utils", **cfg)], options=SETUPTOOLS_OPTIONS)
