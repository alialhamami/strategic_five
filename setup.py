from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in strategic_five/__init__.py
from strategic_five import __version__ as version

setup(
	name="strategic_five",
	version=version,
	description="Strategic system",
	author="shehab",
	author_email="charterp2022@gmail.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
