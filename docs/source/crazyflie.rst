RobotSTEM Crazyflie 机器案例
============================

Crazyflie 是 RobotSTEM 当前完成接入的飞行机器案例。
本章只描述当前机器适配，不代表 RobotSTEM 只能支持飞行器。

.. figure:: _static/robotstem-crazyflie-v1.0.0.png
   :alt: RobotSTEM Crazyflie 案例界面
   :align: center
   :width: 100%

   Crazyflie 案例包含积木分类、三维教室场景和飞行姿态预览。

运行模式
--------

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - 模式
     - 行为
   * - 模拟
     - 只在三维场景中执行，不发送真机控制命令
   * - 真机
     - 用户确认运行后，通过 Python/cflib 控制真实飞行器
   * - 模拟＋真机
     - 执行真机控制并用真实遥测更新三维视图

运动积木
--------

当前案例提供连接、起飞、悬停、移动、转向、降落、
电机自检、遥控手柄、测距、灯环、蜂鸣、相机和集群等积木。

具体程序应使用顺序和等待积木安排动作，并在末尾安排降落或停稳。

三维场景
--------

RobotSTEM 提供教室、家庭、停车场等离线教学场景。
场景可以切换视角、观察轨迹、查看姿态，也可以与真实遥测同步。

定位与扩展
----------

常见配置包括：

* Flow deck V2 光流定位；
* Multi-ranger 测距；
* LED-ring 灯环；
* Buzzer 蜂鸣器；
* AI deck 相机与视觉；
* Lighthouse 或 UWB 定位设置；
* 多 Radio 和多飞行器集群。

.. figure:: _static/robotstem-ai-deck-v1.1-white.png
   :alt: RobotSTEM AI Deck V1.1 硬件照片
   :align: center
   :width: 70%

   AI Deck V1.1 与扬声器示意照片；实际安装和接线以实物与官方资料为准。

软件中选择扩展模块不等于实际已安装。
更换 Deck 前应断电、核对方向和官方兼容性。

录频与实测材料
---------------

以下录屏来自 RobotSTEM 的 Crazyflie 基础功能实测：

* `上电自检录屏 <_static/crazyflie-videos/RobotSTEM_Crazyflie2.1飞行器_上电自检.wmv>`_
* `光流定位悬停录屏 <_static/crazyflie-videos/RobotSTEM_Crazyflie2.1飞行器_光流定位_悬停.wmv>`_
* `光流定位前后移动录屏 <_static/crazyflie-videos/RobotSTEM_Crazyflie2.1飞行器_光流定位_前后移动.wmv>`_
* `光流定位方形航线录屏 <_static/crazyflie-videos/RobotSTEM_Crazyflie2.1飞行器_光流定位_方形航线.wmv>`_
* `AI 生成集群积木录屏 <_static/crazyflie-videos/RobotSTEM_AI生成集群积木.wmv>`_

录屏用于展示软件界面和当时的实测过程，不替代用户自己的飞行前检查、
定位验证、空旷场地测试或安全认证。
