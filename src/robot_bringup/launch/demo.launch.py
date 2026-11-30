from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    zmq_node = Node(
        package='komunikasi_robot',
        executable='zmq_node',
        name='zmq_node',
        output='screen'
    )

    serial_node = Node(
        package='komunikasi_robot',
        executable='serial_node',
        name='serial_node',
        output='screen'
    )
    
    udp_node = Node(
        package='komunikasi_robot',
        executable='udp_node',
        name='udp_node',
        output='screen'
    )

    # camera_node = Node(
    #     package='camera_robot',
    #     executable='camera_node',
    #     name='camera_node',
    #     output='screen'
    # )

    # transform_node = Node(
    #         package='kontrol_robot',
    #         executable='transform_node',
    #         name='transform_node',
    #         output='screen'
    #     )


    return LaunchDescription([
        zmq_node,
        serial_node,
        # camera_node,
        # transform_node,
        udp_node
    ])
