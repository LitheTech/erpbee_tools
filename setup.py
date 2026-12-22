from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in erpbee_tools/__init__.py
from erpbee_tools import __version__ as version

setup(
	name="erpbee_tools",
	version=version,
	description="Tools of erpbee",
	author="Tahmeed",
	author_email="ltl@gmail.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
