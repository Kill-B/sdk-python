from setuptools import setup, find_packages

setup(
    name="killb-sdk-python",
    version="2.0.0",
    packages=find_packages(),
    install_requires=['requests>=2.32.3,<3'],
    author="Kill-B",
    description="SDK for KillB API V2",
    long_description=open('./README.md').read(),
    long_description_content_type='text/markdown',
    url="https://github.com/Kill-B/sdk-python",
    classifiers=['Programming Language :: Python :: 3',
                 'License :: OSI Approved :: MIT License',
                 'Operating System :: OS Independent']
)
