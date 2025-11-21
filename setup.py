from setuptools import setup, find_packages

setup(
    name="db_manager",
    version="0.1.0",
    packages=find_packages(include=["db_manager", "db_manager.*"]),
    include_package_data=True,
    install_requires=[
        "Django>=4.0",
        "djangorestframework>=3.14",
        "psycopg2-binary>=2.9",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Framework :: Django",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.11",
)
