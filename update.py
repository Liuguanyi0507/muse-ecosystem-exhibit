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
}

BLOCK = {"WenyuChiou/academic-writing-skills","duckmartians/G-Labs-Studio","firstmuse-ai/local-turnstile-route","aikarjal/wilmai","nooxebas-sketch/coregold-usdt-vcc-meta-muse-ai-agent-eu-3ds-verification-guide","anhnv02/file-mcp","phcodesage/anti-slop-atlas","hekaixin66-sketch/muse-studio","tungzu89/snap-video-by-museai","peichh/motion-muse"}
QUERIES = ["muse skills", "awesome muse", "muse mcp", "muse agent skills", "muse connectors"]

def fetch(q):
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
        {"q": q, "sort": "stars", "order": "desc", "per_page": 20})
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
                if any(b in blob for b in ["musescore","museum","eeg headband","muse video","muse image","muse-video","muse-image"]):
                    continue
                if name not in CURATED and not any(k in blob for k in ["muse.ai","meta muse","muse skill","muse agent","muse connector","muse mcp","muse code","museai","muse ai"]):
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
    data = {"generated_at": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M"),
            "count": len(items), "items": items[:60]}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", out, data["count"], "items at", data["generated_at"])

if __name__ == "__main__":
    main()
