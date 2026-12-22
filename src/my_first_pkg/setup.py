from setuptools import find_packages, setup

package_name = 'my_first_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='teruyukif0126',
    maintainer_email='339880182+teruyukif0126@users.noreply.github.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'hello = my_first_pkg.hello_node:main',
            'talker = my_first_pkg.talker_node:main',
            'listener = my_first_pkg.listener_node:main',
            'virtual_sensor = my_first_pkg.virtual_sensor_node:main',
            'obstacle_avoid = my_first_pkg.obstacle_avoid_node:main',
        ],
    },
)
