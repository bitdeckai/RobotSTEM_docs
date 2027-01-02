RobotSTEM v1.0.0 正式发布
=========================

RobotSTEM v1.0.0 已完成正式发布。

Windows 安装包
--------------

.. only:: html

   `下载 RobotSTEM v1.0.0 Windows x64 中文版（约 193 MB）
   <../../_static/downloads/RobotSTEM-Setup-1.0.0-x64.exe>`_

* 平台：Windows x64
* 版本：1.0.0
* 类型：桌面安装包
* 当前状态：正式发布

安装前请核对文件来源和 SHA-256：

.. code-block:: text

   73b36ab7212131c5ec37684ef7abd6facd6038b9b76abc0c22f14ec29f504922

Windows 安装包未签名。下载后可先使用系统提供的校验工具核对 SHA-256，
再按安装向导操作。

其他平台
--------

* macOS 安装包：后续版本放置
* Linux 安装包：后续版本放置

版本说明
--------

* Crazyflie 连接采用分阶段超时和 TOC 缓存；
* Lighthouse 支持固件上报容量、接收状态、校准和几何状态；
* 引脚图更新为 AI Deck V1.1 接线与 UART2兼容提示；
* Lighthouse YAML 导入会直接写入飞行器，操作前应导出备份并保持电机停止；
* 几何写入会替换固件支持的全部几何槽位，未列出的旧几何将失效；
* 304 项 Node 测试、47 项 Python 测试及 16 项 Lighthouse 安装包内复测已通过；
* 自动化测试不替代实体飞行、定位和固件兼容性验收。
