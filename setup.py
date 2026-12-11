'''
This script builds the Multi-Horizon Demand Forecasting project as an installable package.
'''

from setuptools import find_packages, setup
from typing import List


HYPHEN_E_DOT = '-e .'


def get_requirements(file_path: str) -> List[str]:
    '''
    Returns the list of packages in requirements.txt.

    Parameters
    ----------
    file_path : str
        The path to the requirements.txt file.

    Returns
    -------
    List[str]
        List of package requirement strings for the project.
    '''
    requirements = []
    with open(file_path) as file:
        requirements = [req.strip() for req in file.readlines()]

        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)

    return requirements


setup(
    name='multi-horizon-demand-forecasting',
    version='0.1.0',
    description='End-to-end multi-horizon retail store-item demand forecasting pipeline with LightGBM and SHAP.',
    author='Gandi Pavan Sai Kumar',
    author_email='pavansai738291@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
)