from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'tb3_gezgin_py'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
        (
            os.path.join('share', package_name, 'config'),
            glob('config/*.yaml')
        ),
        (
            os.path.join('share', package_name, 'maps'),
            glob('maps/*')
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Muhammed Can Önaçan',
    maintainer_email='canonacan26@gmail.com',
    description=(
        'ROS 2 Humble ile TurtleBot3 bes hedef nokta '
        'otonom navigasyon projesi'
    ),
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'gezgin = tb3_gezgin_py.gezgin_node:main',
        ],
    },
)
