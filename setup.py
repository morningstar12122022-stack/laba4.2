from setuptools import setup
from pybind11.setup_helpers import Pybind11Extension, build_ext

ext_modules = [
    Pybind11Extension(
        "stl_list",
        ["stl_list_pybind.cpp"],
        cxx_std=11,
    ),
]

setup(
    name="stl_list",
    ext_modules=ext_modules,
    cmdclass={"build_ext": build_ext},
)