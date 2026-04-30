from setuptools import setup, find_packages

setup(
    name="openclaw-testing-framework",
    version="0.1.0",
    description="用测试工程的思维做AI调教——让AI调教像自动化测试框架一样可标准化、可验证、可复制",
    author="善人 & OpenClaw",
    url="https://github.com/Jack-Long-2022/openclaw-testing-framework",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        # 核心依赖（保持最小）
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-asyncio>=0.21",
            "black>=23.0",
            "mypy>=1.0",
        ],
        "yaml": ["pyyaml>=6.0"],
        "reports": ["jinja2>=3.0"],
    },
    entry_points={
        "console_scripts": [
            "octf=octf.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
