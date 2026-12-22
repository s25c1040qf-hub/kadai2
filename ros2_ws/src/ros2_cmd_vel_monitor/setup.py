from setuptools import find_packages, setup

package_name = 'ros2_cmd_vel_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='kanki',
    maintainer_email='s25c1040qf@chibatech.ac.jp',
    description='TODO: Package description',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
         'cmd_vel_monitor = ros2_cmd_vel_monitor.cmd_vel_monitor:main',
        ],
    },
)
