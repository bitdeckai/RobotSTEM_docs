RobotSTEM 快速开始
==================

.. figure:: ../_static/shared/robotstem-crazyflie-v1.0.0.png
   :alt: RobotSTEM 首次使用界面
   :align: center
   :width: 100%

   从积木编辑、运行模式和三维场景三个入口开始第一次体验。

纯模拟体验
----------

只有查看三维场景和学习积木时，不需要 Python、Crazyradio 或飞行器。

1. 启动 RobotSTEM。
2. 点击“新建项目”，选择当前已接入的机器或使用对应模板。
3. 从积木箱拖入积木并连接。
4. 顶部运行模式选择“模拟”。
5. 点击“运行”，观察三维场景、轨迹、日志和输出。

新建工程时应明确区分“选择机器”和“使用通用积木”：
通用积木适用于多个机器，机器积木只出现在对应机器适配中。

桌面应用开发启动
----------------

以下以 Windows PowerShell 为例：

.. code-block:: powershell

   git clone --branch RobotSTEM https://github.com/bitdeckai/RobotSTEM.git
   Set-Location RobotSTEM
   npm install
   npm install --prefix electron
   npm run electron

开发启动会运行 Angular 开发服务并打开 Electron 桌面窗口。
直接在浏览器中打开前端页面无法使用桌面硬件和 IPC 能力。

当前 Crazyflie 真机环境
------------------------

需要 Python 3.10 或更高版本，并安装 cflib：

.. code-block:: powershell

   py -3 -m pip install --upgrade cflib
   py -3 -c "import cflib; print(cflib.__file__)"

真机测试还需要兼容的 Crazyradio、飞行器 URI、定位方式和空旷安全场地。
