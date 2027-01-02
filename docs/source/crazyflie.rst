RobotSTEM Crazyflie 机器案例
============================

Crazyflie 是 RobotSTEM 接入的第一个机器。
本章按实际使用顺序组织：

1. 快速开始；
2. 运行模式；
3. 运动积木；
4. Deck 与定位；
5. 集群控制；
6. 三维场景；
7. 飞行器配置；
8. 实测录屏；
9. 安全说明。

.. figure:: _static/robotstem-crazyflie-v1.0.0.png
   :alt: RobotSTEM v1.0.0 Crazyflie 案例界面
   :align: center
   :width: 100%

运行模式
--------

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - 模式
     - 行为
   * - 模拟
     - 只在三维场景执行，不发送真机控制指令。
   * - 真机
     - 用户明确运行后，通过 Python/cflib 控制真实飞行器。
   * - 模拟＋真机
     - 执行真机控制，并以真实遥测更新三维视图。

运动积木
--------

Crazyflie 的运动积木包括连接、起飞、悬停、移动、转向、降落和急停保护。
组合积木时应明确高度、距离、速度、等待时间，以及最后的降落或停稳动作。

详细功能
--------

* :doc:`crazyflie-quick-start`
* :doc:`crazyflie-decks`
* :doc:`crazyflie-swarm`
* :doc:`crazyflie-simulator`
* :doc:`crazyflie-config`
* :doc:`crazyflie-tools`
* :doc:`crazyflie-examples`
