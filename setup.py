"""
CrossFit Workout Planner Setup Script
Creates installer and distribution package
"""

from setuptools import setup, find_packages
import sys
import os

# Check Python version
if sys.version_info < (3, 8):
    print("Error: CrossFit Workout Planner requires Python 3.8 or higher")
    sys.exit(1)

# Read README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="crossfit-workout-planner",
    version="1.0.0",
    author="CrossFit Workout Planner Team",
    author_email="info@crossfitplanner.com",
    description="A comprehensive CrossFit workout planning desktop application",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-repo/crossfit-workout-planner",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business :: Scheduling",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: POSIX :: Linux",
        "Operating System :: MacOS",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "ai": ["openai>=1.3.7"],
        "dev": ["pytest>=7.4.3", "pytest-qt>=4.2.0", "black>=23.0.0", "flake8>=6.0.0"],
    },
    entry_points={
        "console_scripts": [
            "crossfit-planner=crossfit_app:main",
        ],
        "gui_scripts": [
            "crossfit-planner-gui=crossfit_app:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.sql", "*.md", "*.txt", "*.db"],
    },
    data_files=[
        ("", ["README.md", "requirements.txt", "LICENSE"]),
        ("database", ["database_schema.sql", "comprehensive_exercise_database.sql"]),
    ],
    zip_safe=False,
    keywords="crossfit workout fitness training programming exercise",
    project_urls={
        "Bug Reports": "https://github.com/your-repo/crossfit-workout-planner/issues",
        "Source": "https://github.com/your-repo/crossfit-workout-planner",
        "Documentation": "https://github.com/your-repo/crossfit-workout-planner/wiki",
    },
)

print("CrossFit Workout Planner setup completed successfully!")
print("\nTo run the application:")
print("  python crossfit_app.py")
print("\nOr install with pip:")
print("  pip install -e .")