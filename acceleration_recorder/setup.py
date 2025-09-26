from setuptools import setup
import os
from glob import glob

package_name = 'acceleration_recorder'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config', glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='Acceleration recorder node',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [
            'acceleration_recorder = acceleration_recorder.acceleration_recorder:main',
        ],
    },
)

