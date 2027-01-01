RobotSTEM 平台通用功能
======================

.. figure:: _static/robotstem-crazyflie-v1.0.0.png
   :alt: RobotSTEM 平台通用界面
   :align: center
   :width: 100%

   工程编辑、积木、三维模拟和运行控制属于同一套平台界面。

工程与编辑器
------------

* 新建、打开、保存、另存为和关闭工程；
* 最近工程与本地工程目录；
* Blockly 可视化积木编辑；
* 文件树、源码编辑和代码预览；
* 重新加载项目时先保存并检查运行状态；
* 底部日志、输出、终端和串口工具。

.. figure:: _static/connections.gif
   :alt: RobotSTEM 三维设备连接界面
   :align: center
   :width: 100%

   平台界面可以连接通用工具、设备拓扑和当前机器适配。

积木是平台通用的表达方式；平台积木与机器积木应分别组织。

AI 编程与对话
-------------

AI 模型配置支持厂商预设、基础字段和高级选项。
支持 OpenAI 兼容接口及 Anthropic Messages 协议。
AI 返回的代码和工程修改需要人工审查，并应先在模拟模式运行。

RobotSTEM Chat 提供：

* 模型管理和多厂商配置；
* AI 对话与编程辅助；
* 工具和技能管理；
* 用户确认后的工程修改流程；
* API 密钥的系统安全存储。

.. figure:: _static/robotstem-ai-v1.0.0.png
   :alt: RobotSTEM AI 编程与对话界面
   :align: center
   :width: 100%

   RobotSTEM Chat 提供模型设置、对话输入、语音输入、工具和技能入口。

ASR 语音输入
------------

ASR 是独立于 AI 模型设置的功能：

* 云端 OpenAI 兼容语音转写；
* 本地 Whisper tiny、base 和 small 模型；
* 麦克风最长录音 60 秒；
* 停止后生成可编辑预览；
* 必须手动放入聊天输入框和手动发送；
* 离线模型识别不会上传录音，不会自动触发设备动作。

.. figure:: _static/robotstem-asr-v1.0.0.png
   :alt: RobotSTEM ASR 语音设置界面
   :align: center
   :width: 100%

   ASR 独立设置云端识别、离线识别、识别语言、服务商和模型参数。

IM 即时通信
-----------

IM 支持微信、QQ、飞书和 Telegram 配置。
微信等平台可以复用已配置的 AI 模型，但远程修改和设备操作仍需要独立确认。

当前远程能力应遵循最小权限原则：

* 先设置发送者白名单；
* 不开放无限制终端命令；
* 真机飞行不由消息平台直接触发；
* 远程积木修改、保存和撤销需要桌面确认；
* 停止网关后应撤销临时权限。

.. figure:: _static/robotstem-im-v1.0.0.png
   :alt: RobotSTEM IM 即时通信设置界面
   :align: center
   :width: 100%

   微信、QQ、飞书和 Telegram 分别配置，并保留本地确认和发送者白名单。
