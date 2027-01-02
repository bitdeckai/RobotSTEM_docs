Crazyflie Deck 与定位扩展
=========================

.. figure:: ../../_static/machines/crazyflie/decks-category.png
   :alt: Crazyflie Deck 分类和积木面板
   :align: center
   :width: 100%

选择扩展积木不表示硬件已经安装，安装前应核对型号、方向、供电和兼容性。

Flow deck V2
------------

Flow deck V2 提供下视光流和高度辅助定位。

* 地面应有纹理、足够光照且避免强反光；
* 起飞前确认定位和高度状态；
* 稳定定位不可用时不执行悬停、航线或相对运动；
* 光流只提供局部运动估计，不代表全局避障。

Multi-ranger
------------

Multi-ranger 提供前、后、左、右、上方向的距离测量。

距离积木不会自动避障。程序必须明确检查数值、
停止方式和异常状态，并考虑传感器视野和反射特性。

LED-ring 与彩色灯板
-------------------

LED-ring 支持固件效果、常用颜色、调色板颜色、逐灯颜色和状态效果。
不同固件支持的效果可能不同。

Brushless Crazyflie 使用上装或下装的 Color LED Deck，
不是旧 LED-ring 灯效类型。可检测灯板、设置 RGB 或关闭灯板；
模拟模式主要输出日志。

Buzzer
------

蜂鸣器可以播放固件内置提示音并设置最长持续时间。
需要支持相应声效的固件和硬件。

AI Deck
-------

AI Deck 可打开相机画面和触发视觉或手势识别。
识别结果必须人工确认，不能在无人看护时直接控制飞行器。

.. figure:: ../../_static/machines/crazyflie/ai-deck-v1.1.png
   :alt: AI Deck V1.1 与扬声器
   :align: center
   :width: 70%

Lighthouse
----------

Lighthouse 可检测定位 Deck、读取基站状态、机载位置和定位质量。
导入 YAML 前导出备份并保持电机停止；
几何写入会替换固件支持的相关几何槽位，未列出的旧几何可能失效。

UWB/Loco
--------

UWB/Loco 可以检测锚点、读取状态和机载融合 XYZ 坐标。
锚点编号、坐标和高度必须与现场一致。
