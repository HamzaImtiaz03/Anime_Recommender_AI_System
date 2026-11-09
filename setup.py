from setuptools import setup,find_packages

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="ANIME-RECOMMENDER",
    version="0.1",
    author="Hamza Imtiaz",
    packages=find_packages(),
    install_requires = requirements,
)