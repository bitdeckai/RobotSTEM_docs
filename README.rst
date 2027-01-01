RobotSTEM 文档
==============

本仓库是 RobotSTEM 桌面平台的用户和开发文档源码。

文档面向多种开源机器平台：

* 平台通用能力；
* 当前已接入的 Crazyflie 机器案例；
* 未来小车、机械臂、机器狗等机器适配；
* 软件开发、构建、测试与安全说明。

本地构建：

.. code-block:: powershell

   py -3 -m pip install -r docs\requirements.txt
   sphinx-build -b html docs\source docs\build\html
