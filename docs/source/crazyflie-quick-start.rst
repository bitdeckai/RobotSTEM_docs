Crazyflie 快速开始
==================

选择模式
--------

1. 新建工程并选择 Crazyflie 2.1+ 或 Brushless。
2. 拖入基础积木或选择基础示例。
3. 顶部运行模式选择“模拟”。
4. 点击运行，观察三维场景、轨迹、日志和输出。

只体验模拟时不需要 Crazyradio、飞行器或 Python。

连接真机
--------

真机使用 Crazyradio 和 cflib：

.. code-block:: powershell

   py -3 -m pip install --upgrade cflib
   py -3 -c "import cflib; print(cflib.__file__)"

连接前确认：

* 操作系统已识别 Crazyradio；
* 飞行器地址和飞行器 URI 匹配；
* 光流、Lighthouse 或 UWB 定位状态可用；
* 电量、链路和周围空旷区域正常；
* 电机自检和飞行程序已拆除螺旋桨或在安全场地执行。
