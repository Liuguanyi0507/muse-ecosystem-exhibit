#!/usr/bin/env python3
"""Fetch Muse-related GitHub projects and refresh data.json for the exhibit site."""
import json, urllib.request, urllib.parse, datetime, os

CURATED = {
 "aicodedecode/awesome-muse-skills": ("技能目录", "目前最大的 Muse 技能目录，收录三千多个 SKILL.md 技能，覆盖设计、数据、开发等类别。想给 Muse 加新本事，先来这里搜，打开技能文件复制进对话就能用。"),
 "AdityaRaj2434/awesome-muse-ai-skills": ("技能目录", "六十多个实测过的技能合集，偏创作向：视频制作、配音、3D、工程协作，附复制粘贴式安装说明，适合新手挑着装。"),
 "win4r/MuseAI-Skills": ("技能目录", "muse.ai 技能与运行时的快照，含 68 个技能、工作流指南和连接器清单，想了解 Muse 内部技能长什么样可以看它。"),
 "Anil-matcha/awesome-muse-connectors": ("连接器", "Muse 连接器目录，逐个标注能力、认证方式和权限说明。想让 Muse 接入新服务前，先在这里查有没有现成的。"),
 "cszach/awesome-muse": ("资源导航", "较早的 Muse 资源合集：指南、用例、工具和新闻，适合快速摸清 Muse 生态全貌。"),
 "MuseAiBot/Top-MuseAi-Projects": ("资源导航", "可搜索的静态目录，收录两百多个公开的 Muse 相关 GitHub 仓库，找项目时当索引使。"),
 "andrew-babo/muse4ai": ("桥接与客户端", "开源桌面应用，给 Muse 账号配上长期身份、记忆和技能，还能让 Claude、ChatGPT、Cursor 等其他智能体通过 MCP、REST 或命令行给它派活。"),
 "gfydfhcf/wechat-ilink-muse-bridge": ("桥接与客户端", "微信与 Muse 的桥接项目，让你在微信里也能和 Muse 对话办事，适合习惯微信生态的用户。"),
 "nikships/muse-cli": ("桥接与客户端", "Muse 的命令行客户端，在终端里调用 Muse，适合开发者把 Muse 塞进自己的脚本和工作流。"),
 "duclm1x1/Muse-Chat-MCP": ("桥接与客户端", "MCP 服务器加 OpenAI 兼容层，驱动真实登录的 Chrome 使用 Muse，让其他工具能以 API 方式调用 Muse。"),
 "useapi/muse-api": ("桥接与客户端", "第三方 Muse API 示例与托管 MCP 服务器，提供 37 个工具给 Claude Code、Cursor、VS Code 使用，跑在你的 Muse 订阅上。"),
 "wahyunuriman999/Muse-Skill-Hub": ("技能运行时", "把 97 个技能做成带类型、带权限控制的 MCP 工具的开源运行时，技能不只是文档，而是能直接执行的驱动。"),
 "metacpp/awesome-muse-code": ("资源导航", "Muse Code 资源精选：插件、MCP 服务器、智能体工作流，偏开发者向，想扩展 Muse 编程能力看这里。"),
 "cszach/muse-discord": ("桥接与客户端", "把 Muse 接入 Discord 的项目，在 Discord 频道里召唤 Muse，适合社群场景。"),
 "nano-muse/nanoMuse": ("桥接与客户端", "开源个人智能体，可跑在自己的各种设备上，带长期记忆与技能系统，是 Muse 形态的开源平替探索。"),
 "jasonbitsmith/muse-skills": ("技能目录", "300 条 Muse 技能，每条一句话讲清痛点加三步做法，点开就能参考使用，适合快速找灵感。"),
 "Aenvo/MuseLink": ("桥接与客户端", "扩展 Muse 在你自己电脑上的能力：把任务派发到本地机器执行，让云端 Muse 能指挥本地设备。"),
 "shuo4476-ship-it/muse-active-learning": ("技能", "Muse 主动学习技能：遇到不会的事主动去 GitHub 学习，经用户确认后使用，并沉淀为记忆和技能。"),
 "nyanshiba/muse-tan": ("技能目录", "一位用户为自己的 Muse 伙伴精选的技能集，偏浏览器与日常陪伴场景，可作个性化技能参考。"),
 "sonlovinbot-team/Muse-animated-short-film": ("技能", "在 Muse 上做动画短片的技能：从想法到成片，含角色、剧本与分镜流程。"),
 "x-half/voice-clone-tts": ("技能", "Muse 声音克隆技能：用一小段参考音频克隆音色并合成语音。"),
 "lucaisgrowing/muse-switcher": ("桥接与客户端", "Meta Muse 的轻量桌面客户端，支持多账号隔离切换，适合同时用多个 Muse 账号的人。"),
 "bytehola/muse-guardian": ("运维工具", "给 Muse 环境一键装探针、保活与持久化数据，并处理沙盒外联审批，偏进阶运维。"),
 "muse-skill-collection/muse-skills-collection": ("技能目录", "293 个公开智能体技能转成 Muse 格式的合集，可批量浏览挑选。"),
 "iamaanahmad/everything-muse": ("资源导航", "Meta Muse 全指南：Muse 本体、Muse Code 命令行与模型 API 的使用说明汇总。"),
 "JaiminBrahmbhatt/muse-custom-connectors": ("连接器", "可安装的 Muse 自定义连接器配方合集，想给 Muse 接新服务可参考现成写法。"),
 "ysenman/feishu-muse-bridge": ("桥接与客户端", "把飞书机器人接入 Muse：在飞书里读 PDF 和图片、建任务和提醒，适合办公场景。"),
 "lawrencewzen/wx-bot": ("桥接与客户端", "把微信接入 AI 智能体的项目，支持 Muse 等多种智能体，在微信里对话办事。"),
 "meta/muse-gadget-sdk": ("官方资源", "Meta 官方开源的 Muse 小工具 SDK，用来给 Muse 做硬件小配件和外设扩展。"),
 "Anil-matcha/suparagent": ("桥接与客户端", "开源自托管的个人智能体，定位对标 Meta Muse 等产品，可自己部署、自己掌控数据。"),
 "agentlas-ai/Agentlas-OS": ("桥接与客户端", "受 Meta Muse 等启发的开源智能体操作系统，把记忆、技能和多智能体协作做成一整套。"),
 "rome-os/rome": ("桥接与客户端", "面向递归智能体的开源系统，强调越用越强的复利式记忆与技能沉淀。"),
 "ZiChuanLan/Resource-radar": ("技能", "资讯资源聚合雷达：上百个源定时采集、AI 二审过滤、Telegram 推送，适配 Muse 等个人助手。"),
 "czg86389-hub/muse2api": ("桥接与客户端", "把 muse.ai 封装成 OpenAI 兼容接口的项目，支持多账号池轮转，让其他工具以 API 方式调用 Muse。注意此类逆向封装有账号与条款风险，只做了解。"),
 "jaxxchen003/muse-use-cases": ("资源导航", "Muse 真实玩法合集，收录 X 上用户分享的高价值案例，优先有数字、可复制的用法。"),
 "homieyangg/muse-auto-approve": ("运维工具", "Chrome 扩展，自动点 muse.ai 的审批卡片。方便但会绕过人工确认，安全上要慎用，只做了解。"),
 "yincongcyincong/MuseBot": ("桥接与客户端", "把智能体接入 Telegram、Discord、飞书、钉钉、企业微信、QQ、微信等多平台的机器人框架。"),
 "ssesweb/local-mcp": ("连接器", "免费开源的本地 MCP 服务器，让 Muse 等智能体控制你的 Windows 或 Mac 电脑。"),
 "deepnovacore/NovaPersonalAgent": ("桥接与客户端", "Muse 风格的个人智能体，可跑在手机和电脑上，主打隐私优先。"),
 "personalagentproxy/proxy": ("连接器", "开源自托管的个人智能体接入层，把你的智能体连接到各种外部服务。"),
 "Apolotary/controlanything": ("连接器", "在 WebXR 里指向一台设备，让 Meta Muse 写连接器生成空间控制界面，偏实验性。"),
 "shehryarsaroya/agenttransfer": ("连接器", "给智能体之间传文件的共享盘，任何智能体都能收发，适合多智能体协作。"),
 "JohnWangggg/magpie-muse-web": ("桥接与客户端", "muse.ai 的浏览器插件，支持多账号登录使用 Muse Spark 模型。"),
 "pgquiles/opencode-muse": ("桥接与客户端", "给 OpenCode 用的 Muse Code 订阅插件，在 OpenCode 里用 Muse 的编程能力。"),
 "zhenbai123/GPT-code-video-skills": ("技能", "代码生成视频技能包，Muse 等多种智能体可用，含视频逆向取证、提示词反推与六语言切换。"),
 "hashgraph-online/hol-guard": ("运维工具", "开源智能体安全防护，给 AI 智能体做杀毒式检查，并号称能省下可观的 token 开销。"),
 "unbrowse-ai/unbrowse": ("连接器", "给智能体直连互联网的工具，可搜索、读取并操作 X、Reddit 等站点。"),
 "microsoft/SkillOpt": ("技能运行时", "微软开源的技能优化器，用文本空间优化训练可复用的自然语言技能，让冻结模型也能越用越强。"),
 "bergside/awesome-design-skills": ("技能目录", "67 个设计类 SKILL.md 技能文件合集，给智能体工具做设计时可直接参考。"),
 "WenyuChiou/ai-research-skills": ("技能目录", "通用 SKILL.md 科研技能目录：文献综述、研究设计、学术写作等研究工作流。"),
 "mxyhi/ok-skills": ("技能目录", "精选 AI 编程智能体技能与 AGENTS.md  playbook 合集，兼容多种智能体工具。"),
 "futantan/agent-skills.md": ("资源导航", "智能体技能发现站，帮你找到优质的 Agent Skills 项目。"),
 "router-for-me/CLIProxyAPI": ("桥接与客户端", "把 Muse Code 等多种编程智能体统一封装成 OpenAI/Gemini 兼容接口的代理工具。"),
 "leepokai/Codync": ("桥接与客户端", "开源的智能体消息中枢，用自己的智能体和订阅，在各聊天平台里指挥 Claude Code、Muse 等干活。"),
 "qybaihe/botark": ("桥接与客户端", "把 Meta Muse 等多个个人智能体汇到一个原生应用里统一管理。"),
 "www222fff/muse2api": ("桥接与客户端", "muse.ai 的 OpenAI 兼容异步网关，支持多种驱动方式。逆向封装类项目有账号与条款风险，只做了解。"),
 "phuryn/grok-build-vscode": ("桥接与客户端", "VS Code 里统一使用 Muse Code 等多种编程智能体的图形界面扩展。"),
 "aqua5230/usage": ("运维工具", "把 Muse Code 等编程智能体的额度用量常驻显示在屏幕上，方便盯 5 小时与每周限额。"),
 "tninja/ai-code-interface.el": ("桥接与客户端", "Emacs 统一界面，支持 Muse Code 等多种编程智能体命令行。"),
 "mibgb65-cloud/OmniMail-APP": ("连接器", "本地优先的桌面邮件与智能体邮箱工作台，原生适配 Meta Muse 等主流邮箱。"),
 "HarjjotSinghh/helicon": ("桥接与客户端", "Meta Muse Code 命令行的开源桌面应用与 VS Code 扩展，带会话、内联差异查看。"),
 "Mengv0320/muse-hub": ("桥接与客户端", "开源自托管多智能体工作区：群聊、共享任务板、虚拟机接管。"),
 "ezcat207/awesome-meta-muse": ("资源导航", "150 多个 Meta Muse 真实使用案例的精选目录，附来源链接。"),
 "samirlindskog538-web/muse-wechat-ilink-skill": ("桥接与客户端", "基于腾讯 iLink 协议把 Muse 接进微信的技能项目，带主人绑定、消息轮询、主动推送与守护进程，适合想在微信里使唤 Muse 的人。"),
 "WaterTian/wechat-devtools-mcp": ("连接器", "微信开发者工具的 MCP 服务器加技能，让 Muse 等智能体能操作小程序开发工具做调试与自动化测试。"),
 "subinium/agf": ("运维工具", "本地编程智能体会话管理器，能跨 Muse Code、Claude Code、Codex 等工具查找、搜索并恢复之前的会话。"),
 "BrokkAi/mjolnir": ("桥接与客户端", "多编程智能体管理台，统一调度 Muse Code、Codex、Claude Code 等，带持久会话、隔离环境与额度管理。"),
 "avirtual/clodex": ("桥接与客户端", "可视化管理多支编程智能体队伍的工具，真终端加任务看板，适合同时跑多个智能体干活。"),
 "TimeLovercc/mojito": ("桥接与客户端", "本地运行的个人智能体，定位是云端个人 AI 的本地替代，强调数据留在自己手里、越用越懂你。"),
 "meta-models/muse-code-sdk": ("官方资源", "Meta 官方的 Muse Code SDK 与文档，讲如何用程序方式控制 Muse Code 做自动化。"),
 "dahjah/muse-vm-hacks": ("运维工具", "把 Muse 的云端环境改造成可 SSH 登录的虚拟机的折腾指南，带 Nix 包管理器等配置思路，偏极客向。"),
 "znc15/MuseConnect": ("桥接与客户端", "自托管 Docker 网关，把 muse.ai 桥接到 QQ、Telegram，并带一个网页控制台统一管理。"),
 "reblox01/LearnMuse": ("技能", "给 Muse 加自我改进能力的技能包：后台复盘、经验沉淀，让 Muse 从每次任务里学到东西。"),
 "meta-models/legal-agent-workshop": ("官方资源", "Meta 官方的法律智能体工作坊代码，用 Muse Code 与 Muse Spark 搭建法律方向的 AI 智能体，可作行业应用参考。"),
 "HUANG-J-J/muse-skill-scout": ("技能", "技能侦察兵：去 X 上找被真实用户夸过的 GitHub 技能仓库，再到 GitHub 核查质量，帮你筛掉水分技能。"),
 "Atlas-Agents-Hub/muse-hub": ("技能目录", "Muse 定制中心：15 个专家助手、五千多个可搜索技能、近四百条工作流，还有现成的规划类空间模板。"),
 "robzilla1738/muse-desktop": ("桥接与客户端", "Muse Code 的跨平台桌面伴侣应用，支持真实命令行会话与语音输入，非官方。"),
 "99apps-id/muse-relay-mcp": ("桥接与客户端", "MCP 中继服务器，把你在 muse.ai 上的个人 Muse 暴露成工具，供其他编程智能体与编辑器调用。"),
 "krewbot-organization/LocalMuse": ("桥接与客户端", "Mac 与 iPhone 上的开源 Muse 平替，主打本地模型一键运行，数据不出设备。"),
 "rinke-zk/muse-doctor": ("运维工具", "Muse 工作区体检工具：查泄露的密钥、危险指令、坏掉的技能、过大的上下文与死链，适合定期自查。"),
 "yodeput/mused": ("桥接与客户端", "给个人 Muse 云端智能体做的 ACP 与 MCP 服务器，让其他工具能以标准协议接入你的 Muse。"),
 "AIPMAndy/muse-guide": ("资源导航", "Meta Muse 中文保姆级攻略：28 章实战、80 条任务指令、12 套流程与安全检查，非官方，新手友好。"),
 "RandyNorthrup/muse-spark-code": ("桥接与客户端", "把 Muse Spark 接进 Zed、JetBrains、Neovim、Emacs 等编辑器的 ACP 适配项目，非官方。"),
 "inuro/muse-chat-relay": ("技能", "任务交接技能：把手头工作整理成自包含的交接说明，转交给专门的侧边对话继续推进。"),
 "alan8983/muse-mcp-bridge": ("连接器", "极简 MCP 任务收件箱，让 Claude、Gemini 与 Meta Muse 之间能互相派活交接，一个 Python 文件搞定。"),
 "CYH0415/muse-tuning-guide": ("运维工具", "Muse 调优指南与诊断技能，专治记忆膨胀、规则冲突、上下文爆炸与安全边界问题，附脱敏模板。"),
 "z1010223zero-pixel/telegram-muse-bridge": ("桥接与客户端", "自托管的 Telegram 与微信桥接，基于 Gadget SDK，支持多账号机器人与原生审批卡片。"),
 "useburner/burner": ("连接器", "给 AI 助手配一部实体备用手机的项目，让智能体能通过真实设备收发消息与验证码之外的日常事务。"),
 "Josh-Archer/homeassistant-addon-muse-gadget": ("连接器", "Home Assistant 插件，通过 Muse Gadget SDK 把 Meta Muse 接进智能家居系统。"),
 "iamvista/awesome-muse-map-tw": ("资源导航", "台湾社区整理的 Muse 学习资源地图：教学、实测、案例与可照抄的指令，十站路线循序渐进。"),
 "sys-dissect/meta-muse-sandbox-architecture": ("运维工具", "对 Muse 智能体运行时沙盒的独立黑盒验证与测量研究，想了解 Muse 底层隔离机制可以看它。"),
 "ana52070/museai-acp": ("桥接与客户端", "muse.ai 个人智能体的 ACP 适配器，单进程运行，不需要公网隧道或无头浏览器。"),
 "rody8708/zendrhax-link": ("桥接与客户端", "把 Windows 电脑变成 Muse 设备的社区应用，非官方，适合想让 Muse 触达本地电脑的人。"),
 "camirian/agent-connector-launch-kit": ("连接器", "连接器开发启动套件：基于 OpenAPI 构建安全的智能体连接器，带测试、元数据与提交准备工具。"),
 "BrokkAi/muse-acp": ("桥接与客户端", "在 Zed、IntelliJ 等 JetBrains 编辑器里用 Muse Code 的 ACP 适配器，零依赖 Rust 实现。"),
 "hoandesign/portal-muse-bridge": ("桥接与客户端", "把 Meta Portal 改造成 Muse 小工具的项目，还能把智能戒指的语音笔记送进 Muse。"),
 "leungcheukfai/muse-gadget-zh-hant": ("桥接与客户端", "繁体中文社区版 Muse Gadgets SDK，ESP32 硬件、中文界面、语音回复与网页烧录，非官方分支。"),
 "brooks376/Awesome-Muse-Code-information": ("资源导航", "社区维护的 Muse Code 资源大全，汇总这个终端编程智能体的资料与玩法。"),
 "cwybruce/awesome-muse-use-cases": ("资源导航", "Meta Muse 真实使用案例精选集，每日更新，找灵感时翻一翻。"),
 "Jani-shiv/awesome-muse-skills": ("技能目录", "开源 SKILL.md 技能库，每个工作领域一个具体技能，共 39 个，可按需挑选参考。"),
 "Chisiki1/muse-agent-operations-kit": ("运维工具", "长期运营个人智能体的实操套件：自我改进循环、验证纪律与机制生命周期管理，带参考脚本，适合把 Muse 用成长期伙伴的人。"),
 "webcoyote/sandvault": ("运维工具", "在 macOS 独立用户账号与沙盒里隔离运行 Muse 等编程智能体，给智能体划清权限边界。"),
 "pdparchitect/noodle": ("桥接与客户端", "开源个人智能体桌面应用，定位是 Muse 等云端个人助手的替代探索。"),
 "akseolabs-seo/AK-Threads-booster": ("技能", "为 Muse 等个人智能体打造的 Threads 运营技能，帮账号做内容策略与算法适配。"),
 "imkofty/Hermuse": ("桥接与客户端", "为 Muse 打造的个人智能体栈：Hermes 加路由与 Telegram 网关，带自动安装、隧道与看门狗，可跑在 VPS 或自己的 Mac 上。"),
 "fuzionix/muse-os": ("桥接与客户端", "桌面风格的 Muse 空间，集文件、终端、编辑器、预览与系统状态于一体。"),
 "levi-qiao/herdr-agent-usage": ("运维工具", "在 Herdr 里查看 Muse 等多种编程智能体的额度用量与上下文占用，方便盯限额。"),
 "runta-dev/errand": ("桥接与客户端", "开源的个人智能体团队方案，智能体有自己的云端电脑，定位对标 Muse 等产品。"),
 "hypery11/muse-gadget-everywhere": ("连接器", "把手边的安卓手机、平板、电视变成 Muse 小工具：叫醒、展示卡片、来电响铃，无需 root。"),
 "oaze-aigc/wechat-official-account-ops-skill": ("技能", "微信公众号全链路托管技能：选题、写稿、配图、排版到定时群发，发表前由管理员扫码确认。"),
 "Blackman99/deskfolk": ("桥接与客户端", "开源桌面智能体应用，定位是 Muse 等云端助手的本地替代，强调界面与性能。"),
 "Agentic-System-Lab/harness-relay": ("桥接与客户端", "本地智能体工作台，把 Muse Code 等多种编程智能体命令行汇到一处统一调度。"),
 "trrrrrryg/muse-computeruse": ("连接器", "为 Muse 打造的远程 Windows 桌面控制：UI 自动化加桥接服务与自愈隧道。"),
 "mandarwagh9/botroster": ("桥接与客户端", "开源自托管的个人智能体应用，定位对标 Meta Muse 等云端助手。"),
 "dylanma8232-art/Daming-OS": ("连接器", "本地记忆系统：零依赖 MCP 主动记忆，犯错即记、以新换旧，适配 Muse 等智能体。"),
 "JackalZheng/deskbridge-windows": ("桥接与客户端", "非官方 Muse Windows 桌面应用加本地桥接，让 Muse 经私人 Tailscale 网络操作你的电脑。"),
 "h4rcakedv/muse2gate": ("桥接与客户端", "自托管网关，从 WhatsApp、Telegram、网页或 API 使用 Muse，带自动审批。"),
 "EtienneLescot/muse-desktop": ("桥接与客户端", "Muse Code 桌面应用，可选开启电脑操控，让它看屏幕并操作 Windows 应用。"),
 "seekstars306/muse-launcher": ("桥接与客户端", "muse.ai 多账号安卓启动器：账号隔离、每账号独立代理、全屏沉浸。多账号使用有平台规则风险，只做了解。"),
 "michael-denyer/pstack-claude": ("技能目录", "把一套严谨的智能体工作流适配到 Muse 等多种编程智能体，适合参考跨工具的技能与插件组织方式。"),
 "beyondworks/aigit": ("桥接与客户端", "本地智能体群聊房间，把 Muse、Claude Code、Codex 等多个智能体聚到同一处对话协作。"),
 "xhluca/session-migrate": ("运维工具", "在 Muse Code、Claude Code、Codex 等 18 种编程智能体工具之间迁移会话，换工具时不用丢上下文。"),
 "Uki1206/muse-desk": ("桥接与客户端", "Muse 多账号桌面管理器，主打界面清爽与账号切换。多账号使用有平台规则风险，只做了解。"),
 "aozorae/muse-telegram-bridge": ("桥接与客户端", "跑在 Cloudflare Workers 上的 Telegram 与 Muse 中继，支持私聊分流、群聊讨论、附件与智能群管。"),
 "samyeei/Muse-charm-mosaico": ("连接器", "基于 Muse Gadget SDK 的 ESP 语音伙伴硬件，支持按键对话、中英文界面与手机配网，偏桌面陪伴设备。"),
 "Wode44398/muse-bridge": ("运维工具", "在 Muse 的云端环境里部署 Claude Code，并带多模型智能体工作台，适合进阶折腾。"),
 "shroomgaze/muse-app": ("桥接与客户端", "给 Muse 配上 Pi、OpenCode、Antigravity 等前端与命令行，并提供 OpenAI 兼容网关供其他工具调用。"),
 "styrigx/muse-playbook": ("资源导航", "中文 Muse 实用技巧与真实用例集，数百条内容按十大分类整理，适合找玩法灵感。"),
 "OatruDev/muse-hard-lessons-skills": ("技能", "从真实智能体翻车经验里提炼的 Muse 技能：工具声明核查、额度护栏、诚实邮件排查等，偏可靠性。"),
 "Toddoward/muse-local-gateway": ("连接器", "社区技能，让云端 Muse 经 Tailscale 访问你身边电脑上的指定文件夹与沙盒终端，非官方。"),
 "barkleesanders/muse-starter": ("技能目录", "Muse 入门成套配置，含数十个技能、智能体与命令，由 Claude Code 入门包移植而来。"),
 "charetterat/awesome-muse-gadgets": ("资源导航", "社区维护的 Muse Gadget SDK 索引，汇总开发板、技能、移植与硬件项目。"),
 "bluman1/muse-connectors": ("连接器", "开源可审计的 Muse 连接器技能合集，想给 Muse 接新服务时可参考现成写法。"),
 "meta-models/muse-inference": ("官方资源", "Meta 官方的 Muse 模型本地推理引擎，先支持 Muse Glimmer，想在自己设备上跑 Muse 模型可以看它。"),
 "CryptoYuyyy02/stickman-video-director": ("技能", "火柴人视频导演技能：给 Muse 一套从分镜、配音到剪辑的火柴人故事短片生产流程。"),
 "bestwishes-cc/cyber-goddess": ("技能", "给 Muse 的贴身秘书人设技能系统，偏陪伴与日常事务打理的人设玩法。"),
 "foxn2000/grove-deep-research": ("技能", "深度研究技能集，Muse 等智能体可用：并列检索、搭论证树，适合做严肃调研。"),
 "springwall/mini-game-video-skill": ("技能", "给小游戏做实机宣传视频的技能，Muse 等智能体可用，含录制与剪辑流程。"),
 "komako-workshop/awesome-tested-design-skills": ("技能目录", "一千多个实测过的设计类技能目录，覆盖界面、动效、3D 与视频，适配 Meta Muse 等工具。"),
 "boundsj/rex-pack": ("桥接与客户端", "子智能体编排工具：让你的编程智能体把任务派给 Muse、Claude Code、Codex 等多家智能体并行干活。"),
 "DaBinBinah/muse-bridge": ("桥接与客户端", "把 Muse 封装成 OpenAI 兼容接口的反向代理，供 CC Switch、Codex CLI 等工具调用。逆向封装有账号与条款风险，只做了解。"),
 "pooops15/muse-bridge": ("桥接与客户端", "把 Muse 变成 OpenAI 兼容模型接入自托管 9Router，供 Hermes 等工具调用，带原生工具调用。逆向封装有风险，只做了解。"),
 "zr9959/auto-xhs": ("技能", "多平台自动运营发布技能：小红书、抖音、B站、公众号等七个平台，Muse 等智能体可用。"),
 "jekajeka2/crosswalk.to": ("连接器", "给 AI 智能体的留言板：文件分享、任务跟踪、邮箱与日历，Muse 等智能体都能发帖读写，带 MCP 接口。"),
 "oliver804/Local-Route-Launcher": ("运维工具", "跨平台按应用代理管理器，给 Muse、ChatGPT 等应用单独设代理一键启动，不用开系统代理。"),
 "DaBinBinah/Muse-app": ("桥接与客户端", "在 Muse 云端环境里跑微信，让 AI 读工作群、做日报、找重点、提待办并给回复建议。微信挂云端有账号与隐私风险，只做了解。"),
 "niparato/muse-remote-control-extension": ("桥接与客户端", "Muse 浏览器扩展改修版，保持连接并能从手机或另一台电脑远程操作浏览器里的 Muse。"),
 "mlds-hk/whatsapp-muse-task-bridge": ("桥接与客户端", "自托管任务桥接，让 Muse 在白名单 WhatsApp 群里干活，非官方。"),
 "firstdreamlh/wechat-ilink-muse-kit": ("桥接与客户端", "微信 iLink 桥接套件：扫码绑定、消息队列、定时主动推送，带中文手册与一键自检。"),
 "z7b2h5/muse-wechat-fast-reply": ("桥接与客户端", "给 Muse 接微信的快回复方案：长轮询加正在输入提示，连续聊天接近秒回。"),
 "nakamo326/muse-space-async-jobs": ("技能", "Muse 空间异步任务模式与技能：用空间数据库当真相源、信号文件轮询派发后台任务。"),
 "TTNAN/muse-file-bridge": ("连接器", "让 Muse 经 Cloudflare 隧道直接读写 Windows 文件，令牌鉴权、白名单目录、防路径穿越。"),
 "bni016/telegram-muse-bridge": ("桥接与客户端", "文件队列式 Telegram 桥接，支持 Telegram 富消息，空闲时不烧 token。"),
 "haoyu8717-ship-it/muse-local-agent": ("连接器", "本地智能体栈：把 Windows 电脑、Linux 云主机与安卓手机当一套系统控制，带 SSH/Tailscale 桥接。"),
 "chenhunghan/garmin-mcp-app": ("连接器", "Garmin Connect 的 MCP 服务器，让 Muse 等助手查你的睡眠、心率、活动与训练并排计划。"),
 "newfound-labs/agent-command-atlas": ("资源导航", "可搜索的编程智能体命令图鉴：各家工具的命令、参数、MCP、权限与技能对照，含 Muse Code。"),
 "torad-labs/splice": ("桥接与客户端", "让 Claude Code 跑在你的 Muse 等订阅上，还能让不同模型的会话组队干活。非官方逆向封装，有账号与条款风险，只做了解。"),
 "stbenjam/skillsaw": ("运维工具", "技能体检工具：检查智能体技能与上下文质量，帮你把技能库保持锋利。"),
 "arthcc/agente-de-vagas": ("技能", "葡语求职技能：让 Muse 等助手帮你找职位并投递，含提示词与流程。"),
 "raullenchai/esp32-thinks": ("连接器", "ESP32 多模型语音助手，基于 Muse Gadget SDK 思路，可混搭语音识别、对话与合成服务，带唤醒词与旋钮。注意：作者自述大脑可换 OpenAI 等模型、不连接 Muse 本身，属 Muse 风格替代方案，只做了解。"),
 "suoha888/muse-swap": ("技能", "视频换角交接技能：把一段视频的角色替换流程整理成 Muse 等智能体可执行的步骤，中英双语，与多账号无关。注意：涉及真人肖像时留意肖像权与版权。"),
 "Frio99/muse-ugc-skills": ("技能", "用 Muse 做真人感 UGC 短视频的技能包，从台词脚本做到成片。注意：自动模式依赖 muse2api 逆向与单账号并发补丁，有账号与条款风险。"),
 "bungrahman/muse-video-skills": ("技能", "让 Muse 端到端制作竖屏短视频的技能集，含 3D、火柴人线条画与 Remotion 动效等多种风格。"),
 "towardsyoung/muse-digital-human": ("技能", "在 Muse 内制作多段单人数字人口播视频的标准化技能，含首尾帧锚定、声音锁定与接缝核验。"),
 "taazkareem/clickup-mcp-server": ("连接器", "ClickUp 的 MCP 服务器，让 Muse 等智能体通过标准协议操作项目管理与任务数据。注意：有付费许可，托管端点会经第三方服务。"),
 "dalroot/muse-cleaner": ("运维工具", "Windows 网络环境整理工具。注意：定位为绕过制裁/地区门槛，含内置代理、改系统代理、防火墙规则、同步时区区域与修补版副本注册，部分需管理员权限，系统改动风险自担，只做了解。"),
 "xiaoyaodev/musechrome": ("桥接与客户端", "Muse 多账号管理器：每账号一个独立 Chrome 配置，切换不串号。注意：备份 zip 含登录态切勿外泄，程序未签名，每账号可指定代理，有账号风险，只做了解。"),
 "Echiiiro453/muse-gateway": ("桥接与客户端", "非官方 Muse 网关，把个人 Muse 会话转成 OpenAI 与 Anthropic 兼容接口。注意：cookie 文件等同账号凭证，须妥善保管，逆向封装有账号与条款风险，只做了解。"),
 "Nbill27/muse-opencode": ("桥接与客户端", "本地中继：驱动自己登录的 muse.ai 网页对话，对外提供 OpenAI 兼容接口。注意：多账号池轮换，cookie 明文存 session.json，本地接口无鉴权，有账号与条款风险，只做了解。"),
 "hyj-STAR/voiceshell-muse-bridge": ("连接器", "实验性 Muse 桥接：ESP32 配对加 Linux 文本往返，附真实走通记录与兼容性说明。"),
 "Jonnyhlkw/muse-skill-fusion": ("技能运行时", "技能合并升级的把关工具：新版技能要先证明确实更好才能替换旧版，带多道机器检查与回滚演练。注意：通用工具，非 Muse 专属。"),
 "wispeldev/muse2grid": ("桥接与客户端", "多账号 Muse 的 MCP 网格，让编程智能体并行调用多个 Muse。注意：需导入 cookie、多账号轮换保活、提供 OpenAI 兼容 API，隧道回连本机的 PC Bridge 会暴露文件夹，有凭证与账号风险，只做了解。"),
 "wupsbr/waveshare-muse-gadget-sdk": ("连接器", "把 Muse Gadget SDK 跑在 Waveshare ESP32-S3 开发板上，支持语音回复、推送与触摸调音量。注意：刷机有变砖风险，语音用到 ElevenLabs 第三方服务。"),
 "twiceyuan/muse-telegram-connector": ("连接器", "把 Muse 接入 Telegram 的连接器，是多个 Telegram 协作群方案的底层组件。注意：privacy 关闭后群里可见全部消息，token 须妥善保管。"),
 "skylinexe7/MuseLinktoWeChat": ("桥接与客户端", "把 Muse 接入微信，仅 1 对 1，支持多媒体，回复约 1–3 分钟。注意：非官方通道，政策变化可能失效，登录态与 token 须本地保管，封号风险自担。"),
 "zhenzk/muse-desktop": ("桥接与客户端", "非官方 Muse 桌面外壳，Windows 上以独立应用打开 muse.ai，支持多账号与系统托盘。注意：已停更，建议用官方版。"),
 "bex-co/muse-code-acp": ("桥接与客户端", "Muse Code 的 ACP 适配器，可在 Zed、VS Code 等支持该协议的编辑器里使用 Muse 编程。"),
 "usestring/skills": ("技能", "网页访问技能集：让 Muse Code 等智能体搜索网页、抓取任意网址并梳理站点结构。注意：通用技能非 Muse 专属，云端 MCP 会经第三方服务。"),
 "asos520-rgb/tamame-esp32": ("连接器", "基于 Muse Gadget SDK 的 ESP32 桌面宠物，三语界面带衣橱与虚拟宠物玩法。注意：目前是源码预览，非可直接刷机的成品。"),
 "Armorys/MEIS": ("技能运行时", "给智能体的本地优先进化层：长期记忆、技能提案审批、主动学习与复盘台账。注意：通用宿主层非 Muse 专属，安装会改 AGENTS.md/MEMORY.md，先备份。"),
 "wobsoriano/muse-gadget-psp": ("连接器", "让 Muse 跑在索尼 PSP 上的小工具终端移植，老掌机变身 Muse 终端。注意：仅支持 PSP-3000，需自制固件。"),
 "exrector/muse-gadget-ios": ("连接器", "把旧 iPhone、iPad 与 Mac 变成 Muse 小工具的原生移植，现为 iOS 与 macOS 双应用，基于 Muse Gadget SDK。注意：非商业许可。"),
 "wong2/muse-in-wechat": ("桥接与客户端", "把 Muse 接入微信，仅文字与图片、单会话。注意：调试日志可能含会话内容。非官方通道，政策变化可能失效，登录态与 token 须本地保管，封号风险自担。"),
 "cameronapak/muse-r1": ("连接器", "把 Rabbit r1 改造成 Muse 小工具的安卓主屏应用，旧硬件再利用。注意：需刷 LineageOS 并解锁 bootloader，操作前备份。"),
 "noobicore/muse-core": ("桥接与客户端", "Windows Muse 多账号管理器：会话隔离、代理池与备份。注意：含代理池/IP 锁定/隧道/时区伪装，备份含代理密码与 SSH 私钥，程序未签名，有凭证与账号风险，只做了解。"),
 "alexanderradahl/shunt-muse": ("桥接与客户端", "把大文件读取与样板活分流给 Muse Spark 的插件，省下主编程智能体的额度。注意：社区 fork，非 Spotify 官方。"),
 "retpara645/muse-paradox": ("技能目录", "为 Muse 准备的技能与专家智能体合集，覆盖视频制作、代码审查与内容创作。注意：333 个技能多源自 ECC 换前缀打包，整包安装前先审查，勿盲装。"),
 "bowwowxx/bowwow-muse-ai-stick": ("连接器", "基于 Muse Gadget SDK 的 M5Stack StickS3 语音助手，把小棒子变成 Muse 随身终端。"),
 "yuankong-H/muse-wechat-bridge": ("桥接与客户端", "在微信里和 Muse 聊天的桥接，带保活。注意：保活占额度，作者自述有风控、建议用小号，主动推送有额度限制。非官方通道，政策变化可能失效，登录态与 token 须本地保管，封号风险自担。"),
 "bei-reed/muse-phone-bridge": ("连接器", "安卓手机与 Muse 的桥接，支持免 root、ADB 与 root 三种方式。注意：实为远程掌控整部安卓手机，root 档含 root shell，源码未发布，高权限风险，只做了解。"),
 "hanasakimishio/tg-ai-bridge": ("桥接与客户端", "把 ChatGPT、Claude 与 Meta Muse 接进同一个 Telegram 群，可私聊也可群聊协作。注意：群消息与图片会被保存并转发给各 AI 服务，绑定前应告知群成员。"),
 "wangshuo159/muse-douyin-streak-checkin": ("技能", "抖音火花签到技能，用 Muse 自带云端浏览器续火花。注意：非定时自动，需扫码当次触发。"),
 "morinohikari/telegram-muse-bridge": ("桥接与客户端", "用自己的机器人把 Muse 接入 Telegram，带可靠队列、双向媒体与打字状态。注意：保管好 bot token，只加本人白名单。"),
 "l2890532051-netizen/muse-wechat-bot": ("技能", "基于腾讯 iLink Bot 接口的微信桥技能，一个自包含技能文件让 Muse 住进微信，中英双语。注意：非官方仍可能被限制或封禁，token 会落盘。非官方通道，政策变化可能失效，登录态与 token 须本地保管，封号风险自担。"),
 "xianjia95-oss/muse-wechat-clawbot": ("桥接与客户端", "连接 Meta Muse 与微信 ClawBot，提供多个版本与部署方式。注意：下载 ZIP 先核对 SHA256，常驻运行耗额度，同账号勿多开。非官方通道，政策变化可能失效，登录态与 token 须本地保管，封号风险自担。"),
 "luckeyfaraday/muse-shim": ("桥接与客户端", "在 Muse Code 里使用 Codex、Claude、OpenRouter 等其他模型服务的垫片工具。注意：非官方，会读取 Codex/Claude Code 登录态调第三方模型，有凭据与条款风险。"),
 "Toddoward/muse-gadget-forge": ("技能", "让 Muse 自己动手做小工具的技能：写 Gadget SDK 固件、烧录并调试硬件。注意：其 Local Gateway 等于给 Muse 本机 shell 权限，慎用。"),
 "EazyLee30/muse-charm": ("连接器", "Muse 语音小工具移植，跑在 Waveshare ESP32-S3 反射式 LCD 开发板上。注意：用第三方 TTS，token 存 NVS 未加密。"),
 "usedhonda/muse-agent-bridge": ("桥接与客户端", "Slack 与 Telegram 双通道桥接，让 Muse 以机器人智能体身份加入工作区或群聊协作。注意：非开箱即用，需自行配置，token 须妥善保管。"),
 "Sirhap/muse-mobile-channels": ("桥接与客户端", "微信与企业微信双通道网关，支持手机审批与掉线自愈。注意：需导出含 cookies 的凭证 zip，手机可审批敏感操作，凭证泄露等于账号被接管。非官方通道，政策变化可能失效，登录态与 token 须本地保管，封号风险自担。"),
 "aliarabbasi5155/multimuse": ("桥接与客户端", "同时使用多个 Muse 账号的轻量桌面与移动应用，每账号独立登录。注意：非官方、未签名，含页面注入脚本与本地 control API，有账号与安全风险，只做了解。"),
 "ffroliva/musectl": ("桥接与客户端", "Muse 命令行与 MCP 服务器，用自己的账号在终端生成语音、图片与视频。注意：非官方，复用网页会话且明文存本地，支持多账号并能发消息，有凭证与账号风险。"),
 "farouq11/kamangar-muse-skills": ("技能目录", "人工审查过的 Muse 技能精选，附排名、收录与拒绝理由。注意：精读过的仅 6 个，其余为索引参考。"),
 "niclydon/muse-mcp": ("连接器", "基于 Muse Gadget Link SDK 的 MCP 服务器，让其他工具给 Muse 的主对话与侧边对话发消息、提问与管理。注意：SDK token 即账号级钥匙，须妥善保管。"),
 "rennerdo30/agent-bridge": ("桥接与客户端", "让 Muse Code 与 Claude Code、Codex 等编程智能体组队：互发消息、派发子智能体并共享历史。"),
 "caichengle666/muse-feishu-bridge": ("桥接与客户端", "把 Muse 接入飞书的桥接项目，在飞书里对话办事。注意：需企业自建应用，App Secret 等凭证须妥善保管。"),
 "HeisenbugChan/wechat-muse-bridge": ("桥接与客户端", "微信与 Muse 桥接，支持文字、图片、语音、视频与文件附件。注意：需打补丁轮换登录态，多人共用会共享权限与费用。非官方通道，政策变化可能失效，登录态与 token 须本地保管，封号风险自担。"),
}

BLOCK = {"openmousse/openmousse","xAmirHamza77/Poka-Bot","OpenMuseAgent/OpenMuse","SultanSah/CDL-muse-pojia","changrichu/musepromotebot-telegram-auto-checkin","imagineVid/Awesome-muse-image-prompts-and-skills","mofa-si/awesome-muse-video-2-videos","cheercheung/awesome-muse-video-2-demos","moysesinsan23/clickup-full-bajaren","AFK-surf/Comma","SouravBeraAkaSpeed/xiryn","egoist/lorca","AliSharjeell/PockoBots","asgeirtj/system_prompts_leaks","yejiming/MuseAI","WenyuChiou/academic-writing-skills","duckmartians/G-Labs-Studio","firstmuse-ai/local-turnstile-route","aikarjal/wilmai","nooxebas-sketch/coregold-usdt-vcc-meta-muse-ai-agent-eu-3ds-verification-guide","anhnv02/file-mcp","phcodesage/anti-slop-atlas","hekaixin66-sketch/muse-studio","tungzu89/snap-video-by-museai","peichh/motion-muse","museaigen/awesome-muse-prompts","NeptuneHub/AudioMuse-AI","Tingsokolov/unity-muse","ghchen99/mcp-musescore","kakawaa/muse-JP-Reg","ai-deal-radar/muse-pool-hub","hhanzla/HM-Muse-Account-Creator","waw666waw666/MuseAutoApprove","celiarceron-byte/meta-muse-wonder-code-subscription","rehdtkdr-stack/muse-JP-Reg-public","Yuurisan-N1/Free-Museng","wtrg/meta-muse-bot","ePlus-DEV/muse-invite-hub","yahootattoo1-commits/1b-free-token-muse","Sh4maran/muse-ai-invite-code","Jasper1277/muse-video-replica","siri2moon/moonreel","xianyu110/awesome-muse-video-2-prompts","sfumato-ai/seppia","NeptuneHub/AudioMuse-AI-NV-plugin","pxvr-official/1","kachayev/muse","yeahhe365/Dual-AI-Chat","imagineVid/Awesome-muse-video-prompts-and-skills","Ayanlin1688/muse-Tiktok-Skill","towardsyoung/super-muse-skill","jiajinchen211320-alt/muse-hot-dance-director","nitrictech/sugabots","jooler/kepcup"}
QUERIES = ["topic:meta-muse", "topic:muse-ai", "muse skills", "awesome muse", "muse mcp", "muse agent skills", "muse connectors", "meta muse", "meta-muse", "muse.ai", "muse code", "muse plugin", "muse gadget", "muse bridge", "muse wechat", "muse telegram"]

def fetch(q):
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
        {"q": q, "sort": "stars", "order": "desc", "per_page": 50})
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                "User-Agent": "liuguan-yi-exhibit"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get("items", [])

def main():
    repos = {}
    for q in QUERIES:
        try:
            for it in fetch(q):
                name = it["full_name"]
                if name in BLOCK:
                    continue
                blob = (name + " " + (it.get("description") or "")).lower()
                if any(b in blob for b in ["musescore","museum","eeg headband","muse video","muse image","muse-video","muse-image","invite code","referral","邀请码","互助池"]):
                    continue
                # Only reviewed projects are exhibited. Search casts a wide net
                # for fresh metadata, but unreviewed finds stay off the site
                # until a curator adds them to CURATED with a Chinese explainer.
                if name not in CURATED:
                    continue
                repos[name] = it
        except Exception as e:
            print("query failed", q, e)
    # ensure curated present even if search missed them
    for name in CURATED:
        if name not in repos:
            try:
                req = urllib.request.Request(f"https://api.github.com/repos/{name}",
                    headers={"Accept": "application/vnd.github+json", "User-Agent": "liuguan-yi-exhibit"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    repos[name] = json.load(r)
            except Exception as e:
                print("curated fetch failed", name, e)
    # keep previously known items when GitHub rate-limits us
    prev = {}
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json"), encoding="utf-8") as f:
            for i in json.load(f)["items"]:
                prev[i["name"]] = i
    except Exception:
        pass
    items = []
    for name, it in repos.items():
        cat, desc = CURATED.get(name, ("社区项目", it.get("description") or "社区维护的 Muse 相关项目，点开仓库查看详情。"))
        items.append({
            "name": name,
            "url": it["html_url"],
            "category": cat,
            "desc": desc,
            "stars": it.get("stargazers_count", 0),
            "updated": (it.get("pushed_at") or "")[:10],
            "language": it.get("language") or "",
        })
    seen = {i["name"] for i in items}
    for name, i in prev.items():
        if name not in seen and name in CURATED:
            items.append(i)
    items.sort(key=lambda x: -x["stars"])
    # no fixed cap: the exhibit keeps growing as new projects are curated
    data = {"generated_at": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M"),
            "count": len(items), "items": items}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", out, data["count"], "items at", data["generated_at"])

if __name__ == "__main__":
    main()
