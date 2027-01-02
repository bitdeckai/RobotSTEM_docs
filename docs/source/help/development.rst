RobotSTEM 开发与构建
====================

.. figure:: ../_static/shared/robotstem-crazyflie-v1.0.0.png
   :alt: RobotSTEM 桌面应用开发界面
   :align: center
   :width: 100%

   Electron、Angular、积木编辑器和三维场景共同构成桌面应用。

当前技术栈
----------

* Electron 桌面应用；
* Angular 前端；
* Blockly 积木；
* Three.js 三维场景；
* Node.js 和系统 IPC；
* Python/cflib Crazyflie 真机通信；
* Read the Docs/Sphinx 文档。

前端与桌面开发
--------------

.. code-block:: powershell

   npm run start
   npm run electron
   npm run ng -- build --configuration development

完整生产构建和桌面安装包：

.. code-block:: powershell

   npm run build
   npm run build:desktop

回归测试
--------

.. code-block:: powershell

   node --test scripts\test-robotstem-product.cjs

自动化测试不代表实体硬件、真实飞行、固件刷写或安装向导已经验收。

文档构建
--------

文档仓库使用 Sphinx 和 Read the Docs：

.. code-block:: powershell

   py -3 -m pip install -r docs\requirements.txt
   sphinx-build -b html docs\source docs\build\html
