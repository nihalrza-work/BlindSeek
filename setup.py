import os
from setuptools import setup, find_packages

# Get the directory where setup.py is located
here = os.path.abspath(os.path.dirname(__file__))

# Build the absolute path to requirements.txt
req_path = os.path.join(here, "requirements.txt")

# Read requirements safely
with open(req_path, "r") as f:
    requirements = f.read().splitlines()

setup(
    name="BlindSeek",
    version="1.0.0",
    description="Automated SQLi Database Fingerprinting & Behavioral Analysis Engine",
    packages=find_packages(),
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "blindseek=src.main:main",
        ]
    },
)
