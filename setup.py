"""Setup configuration for token-calculator package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="token_calculator",
    version="1.0.0",
    author="Pranesh",
    author_email="praneshmadhan646@gmail.com",
    description="Production-grade token counter for PDF, TXT, DOCX, MD, and PPTX files using real GPT tokenization",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Pranesh-2005/Token-Calculator",
    project_urls={
        "Bug Tracker": "https://github.com/Pranesh-2005/Token-Calculator/issues",
        "Documentation": "https://github.com/Pranesh-2005/Token-Calculator#readme",
        "Source Code": "https://github.com/Pranesh-2005/Token-Calculator",
    },
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Text Processing :: Linguistic",
        "Topic :: Office/Business",
        "Development Status :: 5 - Production/Stable",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "token_calculator=token_calculator.core:main",
        ],
    },
    keywords="token counter GPT tiktoken PDF DOCX PPTX TXT MD NLP LLM",
    include_package_data=True,
)