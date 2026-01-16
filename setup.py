"""Package setup"""

from setuptools import setup, find_packages

setup(
    name="money_mule_detection_investigation",
    version="0.1.0",
    description="Multi-agent system for money_mule_detection_investigation",
    packages=find_packages(),
    install_requires=[
        "langchain>=0.3.0",
        "langchain-openai>=0.2.0",
        "langchain-anthropic>=0.3.0",
        "langchain-google-genai>=2.0.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.0.0",
    ],
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "money_mule_detection_investigation=cli:main",
        ],
    },
)