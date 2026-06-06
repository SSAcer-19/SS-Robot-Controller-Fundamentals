from setuptools import find_packages, setup

package_name = 'ss_robot_controller'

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
    maintainer='ssacer-19',
    maintainer_email='ssacer-19@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "test_node = ss_robot_controller.ss_first_node:main",
            "draw_circle=ss_robot_controller.draw_circle:main",
            "pose_subscriber=ss_robot_controller.pose_subscriber:main"
        ],
    },
)
