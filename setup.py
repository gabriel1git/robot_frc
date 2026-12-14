from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'robot_frc'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),

    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name,['package.xml']),
        # Arquivos Launch
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        # Arquivos URDF
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.urdf') + glob('urdf/*.xacro')),
        # Arquivos STL
        (os.path.join('share', package_name, 'meshes', 'swerve', 'cjt01'), glob('meshes/swerve/cjt01/*.stl')),
        (os.path.join('share', package_name, 'meshes', 'swerve', 'wheel'), glob('meshes/swerve/wheel/*.stl')),
        (os.path.join('share', package_name, 'meshes', 'swerve', 'base'), glob('meshes/swerve/base/*.stl')),
        # Arquivos de configuração
        (os.path.join('share', package_name, 'config'),glob('config/*.yaml')),
        # Mundos do Gazebo
        (os.path.join('share', package_name, 'worlds'),glob('worlds/*.sdf')),
    ],

    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='gabriel',
    maintainer_email='ggabriel9925@gmail.com',
    description='Simulação e controle do robô FRC Swerve',
    license='TODO: License declaration',

    extras_require={
        'test': [
            'pytest',
        ],
    },

    entry_points={
        'console_scripts': [
        ],
    },
)