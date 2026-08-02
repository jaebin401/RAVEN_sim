from glob import glob
import os

from setuptools import find_packages, setup


package_name = 'raven_sim_demo'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         [f'resource/{package_name}']),
        (f'share/{package_name}', ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
         glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jae',
    maintainer_email='anjaebin200701@gmail.com',
    description=(
        'Open-loop JointState demonstration publisher for RAVEN '
        'visualization.'
    ),
    license='TODO: License declaration',
    entry_points={
        'console_scripts': [
            'joint_state_demo = '
            'raven_sim_demo.joint_state_demo:main',
        ],
    },
)
