from setuptools import setup, find_packages

setup(
    name='feedback_mechanism',
    version='0.1.0',
    packages=find_packages(),
    description='A package that uses pandas and Azure data tables.',
    author='DavisAgyemang',
    url='https://github.com/DavisAgyemang/Universal_Feedback_tool',

    # 🔑 KEY SECTION: Dependencies
    install_requires=[
        'pandas',
        'azure-data-tables',

    ],

)