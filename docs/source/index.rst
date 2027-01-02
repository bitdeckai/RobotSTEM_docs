RobotSTEM 用户文档
==================

RobotSTEM 是面向开源机器与物理世界的 AI 编程桌面平台。
它把积木编程、代码编辑、三维模拟、AI 辅助、语音输入、消息平台、
工程管理和设备交互放在一个应用中。

.. image:: _static/shared/robotstem-crazyflie-v1.0.0.png
   :alt: RobotSTEM 首个机器案例：Crazyflie
   :width: 100%

.. important::

   **Crazyflie 是 RobotSTEM 接入的第一个机器，不是平台的边界。**
   未来还会接入小车、机械臂、机器狗等平台。本文档会明确区分：
   平台通用能力、当前已支持的机器能力，以及针对具体机器的操作说明。

文档入口
--------

.. toctree::
   :maxdepth: 2
   :caption: RobotSTEM 通用功能

   common/overview
   common/get-started
   common/settings
   platform/project
   platform/ai
   platform/asr
   platform/im

.. toctree::
   :maxdepth: 2
   :caption: RobotSTEM 平台功能

   machines/index
   machines/crazyflie/index
   machines/crazyflie/quick-start
   machines/crazyflie/decks
   machines/crazyflie/swarm
   machines/crazyflie/simulator
   machines/crazyflie/config
   machines/crazyflie/tools
   machines/crazyflie/examples
   machines/future-platforms

.. toctree::
   :maxdepth: 2
   :caption: 下载与开发

   download/release
   help/safety
   help/development
   help/faq
   help/structure
