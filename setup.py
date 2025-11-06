import json
from setuptools import setup, find_packages

with open('package.json') as f:
    package = json.load(f)

package_name = package["name"].replace(" ", "_").replace("-", "_")

setup(
    name=package_name,
    version=package["version"],
    author=package.get('author', ''),
    packages=find_packages(exclude=['tests*']),
    include_package_data=True,
    license=package['license'],
    description=package.get('description', package_name),
    url=package.get('homepage', ''),
    install_requires=[
        'dash>=2.0.0',
    ],
    classifiers=[
        'Framework :: Dash',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    python_requires='>=3.7',
)
