RobotSTEM 文档目录规范
======================

新增页面和素材时，请严格使用下面的固定目录结构。

RST 文档结构
------------

.. code-block:: text

   docs/source/
   ├── index.rst
   ├── common/                 通用入口、快速开始、设置
   ├── platform/               RobotSTEM 平台通用功能
   ├── machines/
   │   ├── index.rst           已接入机器目录
   │   ├── crazyflie/          Crazyflie 专题
   │   └── <machine>/          后续机器的独立专题
   ├── download/               安装包和正式发布
   ├── help/                   安全、开发、常见问题和目录规范
   └── _static/                图片、动图、视频和安装包

新增机器时
----------

每种机器建议创建独立目录：

.. code-block:: text

   machines/<machine>/
   ├── index.rst
   ├── quick-start.rst
   ├── config.rst
   ├── simulator.rst
   ├── tools.rst
   └── examples.rst

同时在首页的机器目录中加入该页面，并在 ``machines/index.rst`` 中更新机器状态。

新增静态素材时
--------------

* 平台通用截图放在 ``_static/shared/``；
* 机器截图放在 ``_static/machines/<machine>/``；
* 机器演示视频放在 ``_static/videos/<machine>/``；
* 安装包放在 ``_static/downloads/``；
* 不要继续把所有截图和视频堆放在 ``docs/source/`` 根目录；
* 大于 GitHub 普通文件限制的文件使用现有 Git LFS 配置。
