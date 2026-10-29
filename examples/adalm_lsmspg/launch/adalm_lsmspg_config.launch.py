# Copyright 2026 Analog Devices, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Launch file to configure AD5592R channels for servo demo.

Sets scale on DAC ch4 (drive) and ADC ch5 (position), and parks the DAC at 1.25 V (motor stopped).
"""

from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch.substitutions import FindExecutable


def generate_launch_description():
    scale = 0.6103515629
    raw = 2048  # 1.25 V = motor stopped

    ch4_dac_cfg = ExecuteProcess(
        cmd=[
            [FindExecutable(name='ros2'),
             ' service call ',
             ' /adi_iio_node/AttrWriteString adi_iio/srv/AttrWriteString ',
             f"\"{{ \
                attr_path: 'ad5592r/output_voltage4/scale', \
                value: {scale} \
            }}\" ;"],
            [FindExecutable(name='ros2'),
             ' service call ',
             ' /adi_iio_node/AttrWriteString adi_iio/srv/AttrWriteString ',
             f"\"{{ \
                attr_path: 'ad5592r/output_voltage4/raw', \
                value: {raw} \
            }}\" ;"],
        ],
        shell=True,
    )

    ch5_adc_cfg = ExecuteProcess(
        cmd=[
            [FindExecutable(name='ros2'),
             ' service call ',
             ' /adi_iio_node/AttrWriteString adi_iio/srv/AttrWriteString ',
             f"\"{{ \
                attr_path: 'ad5592r/input_voltage5/scale', \
                value: {scale} \
            }}\" ;"],
        ],
        shell=True,
    )

    return LaunchDescription([
        ch4_dac_cfg,
        ch5_adc_cfg,
    ])
