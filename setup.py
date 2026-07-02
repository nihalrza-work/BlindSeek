from setuptools import setup

setup(
    name="BlindSeek",
    version="1.0.0",
    description="Automated SQLi Database Fingerprinting & Behavioral Analysis Engine",
    author="Nihal Raza",
    packages=["src"],
    install_requires=[
        "requests",  # Need this for the HTTP engine later
    ],
    entry_points={
        "console_scripts": [
            "blindseek=src.main:main",
        ]
    },
)