####################################################################
# Copyright (c) 1997-2025 OpenMP Architecture Review Board.        #
#                                                                  #
# Permission to copy without fee all or part of this material is   #
# granted, provided the OpenMP Architecture Review Board copyright #
# notice appears. Notice is given that copying is by permission of #
# the OpenMP Architecture Review Board.                            #
####################################################################

from setuptools import setup, find_packages

setup(
    name="omp_lib",
    version="0.1.0",
    author="OpenMP(R) Architecture Review Board",
    description="Python stub implementation of OpenMP runtime library functions",
    long_description="A Python module that provides stub implementations for OpenMP runtime library functions, simulating a single-threaded environment.",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
