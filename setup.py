from setuptools import setup

setup(
    name="obscura",
    version="1.0.0",
    py_modules=["obscura"],
    install_requires=[
        "requests>=2.20.0",
        "urllib3>=1.26.0",
    ],
    python_requires=">=3.10",
)
