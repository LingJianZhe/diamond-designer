# diamond-designer

**AI Designer Skills · 四平台通用。** A cross-platform design skill for Claude, ChatGPT, Gemini & DeepSeek: seed, critique, subtract.

把 Anshu Chimala《How to turn your AI into a world-class designer》（Lenny's Newsletter）的双钻石三阶段方法，加上 Rams、Ive、Norman 等设计经典，做成一套能在 Claude、ChatGPT（GPT / Codex）、Gemini、DeepSeek 上运行的 skills。

- **Discover**：用种子字符串从模型外部注入随机性，用"世界 brief"把野心写进提示词。
- **Define**：只看截图的独立评审员 + 构建者循环，直到评审员独立给出 9/10；评审和构建最好用不同的模型。
- **Deliver**：逐元素做减法，去掉 AI 痕迹，文案人工化，再按 Rams 十原则和 Norman 交互原则终检。

## 包里有什么

```
ai-designer/                     核心 skill（Agent Skills 开放标准，Claude / ChatGPT / Codex / Gemini 直接加载）
  SKILL.md                       完整流程，单独使用也能跑通
  scripts/seed.py                生成种子 + 8 轴设计骰子（只用 Python 标准库）
  references/
    discover.md                  种子原理、骰子选项表、野心 brief 示例、品味三步
    define.md                    截图命令、模型串联、图像/视频生成、API key 卫生
    deliver.md                   减法盘点表、文案人工化、终检
    critic-prompt.md             固定评审提示词（中英双语）与各平台的"全新上下文"做法
    slop-checklist.md            AI 痕迹清单：视觉 / 英文文案 / 中文文案 / 代码
    masters.md                   大师透镜库：20 个方法来源 + 16 个风格透镜 → 具体动作与检查
    platforms.md                 给模型看的各平台运行说明
design-critic/SKILL.md           独立评审员 skill（在新对话里用）
platforms/
  claude/agents/design-critic.md Claude Code 评审子代理
  chatgpt/custom-gpt-designer.md Custom GPT：AI 设计师（Instructions 约 2500 字符）
  chatgpt/custom-gpt-critic.md   Custom GPT：设计评审
  gemini/canvas-prompt.md        在 Gemini Canvas 里用的启动提示词
  deepseek/system-prompt.md      DeepSeek 调校版提示词（API system prompt / 网页版首条消息）
dist/ai-designer.zip             核心 skill 打包，用于上传
dist/design-critic.zip           评审 skill 打包，用于上传
```

## 安装与使用

### Claude

- **claude.ai**：在 Skills 设置页上传 `dist/ai-designer.zip` 和 `dist/design-critic.zip`。也可以直接点对话里的保存卡片，不过卡片只保存 SKILL.md，不含 references 和脚本；SKILL.md 自身已能跑完整流程，references 是加深版。
- **Claude Code**：把 `ai-designer/` 复制到 `~/.claude/skills/`，把 `platforms/claude/agents/design-critic.md` 复制到 `~/.claude/agents/`。Windows PowerShell：

  ```powershell
  Copy-Item -Recurse .\ai-designer "$env:USERPROFILE\.claude\skills\"
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\agents" | Out-Null
  Copy-Item .\platforms\claude\agents\design-critic.md "$env:USERPROFILE\.claude\agents\"
  ```
- **用法**：直接说"用 ai-designer 给我的番茄钟 App 做一个落地页"。Claude Code 会自己生成种子、截图、调用评审子代理循环到 9/10。claude.ai 没有子代理，它会请你开新对话用 design-critic 评审。

### ChatGPT / Codex

- **Codex CLI**：复制到 `~/.agents/skills/ai-designer/`（Windows：`%USERPROFILE%\.agents\skills\`）。用 `$ai-designer` 或 `/skills` 调用。评审用子代理，或 `codex exec --ephemeral --image shot.png "<评审提示词>"`。
- **ChatGPT 桌面 App**：支持独立 skill 文件夹（SKILL.md 格式），添加 `ai-designer/` 后在对话里输入 `@` 选择。具体菜单位置以 App 当前版本为准。
- **ChatGPT 网页（Custom GPT）**：按 `platforms/chatgpt/custom-gpt-designer.md` 建"AI 设计师"，把 `ai-designer/references/` 下 7 个文件传进 Knowledge，打开代码执行、图像生成和 Canvas。再按 `custom-gpt-critic.md` 另建一个"设计评审"GPT。两个 GPT 分开用，评审员才看不到代码。

### Gemini

- **Gemini App（网页 / Mac）**：个人账号的 Gems 已在 2026-11-17 变为只读，会在 **2026-12-17 删除**，改用 skills。到 Customize → Skills 导入 `ai-designer/SKILL.md` 和 `design-critic/SKILL.md`。想带上 references，把整个 `ai-designer/` 文件夹用"Replace skill"上传；如果 `scripts/` 被拒，删掉再传，Gemini App 本来也跑不了脚本。输入 `/ai-designer` 调用。
- **Gemini Canvas**：skills 目前不能和 Canvas 一起用。要在 Canvas 里边做边看，把 `platforms/gemini/canvas-prompt.md` 作为第一条消息。
- **Gemini CLI**：`gemini skills install ./ai-designer`，或复制到 `~/.gemini/skills/`（也认 `~/.agents/skills/`，和 Codex 共用一份）。首次激活会请你确认。评审用子代理，或 `gemini -p "<评审提示词> @shot.png"`。
- **Gemini 的长处**：视觉理解强，非常适合当其他平台的评审员。

### DeepSeek

- **网页版 / App**：没有自定义指令入口。新对话第一条消息粘贴 `platforms/deepseek/system-prompt.md` 两条分隔线之间的内容，然后说需求。没有子代理，评审请拿截图去其他平台的 design-critic。
- **API**：同一段内容作为 system prompt：

  ```python
  import os
  from openai import OpenAI
  client = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url="https://api.deepseek.com")
  system = open("platforms/deepseek/system-prompt.md", encoding="utf-8").read().split("\n---\n")[1]
  resp = client.chat.completions.create(
      model="deepseek-flash",
      messages=[{"role": "system", "content": system},
                {"role": "user", "content": "给我的番茄钟 App 做一个落地页，用户是自由职业者"}],
      temperature=1.3,  # Discover 阶段；DeepSeek 官方建议创意写作 1.5、编程 0.0
  )
  print(resp.choices[0].message.content)
  ```
  思考模式的开关参数以 DeepSeek 官方文档为准。
- **在 Claude Code / OpenCode 里用 DeepSeek**：按 DeepSeek 官方的 coding agents 指南配置（`ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic` 等），然后按上面 Claude Code 的方式安装，整套 skill 和评审子代理都能用。注意：`deepseek-flash` 能看图，`deepseek-v4-pro` 会把图片替换成"[Unsupported Image]"。按官方推荐配置时 opus 也指向 deepseek-flash；如果你把 opus 指向了 v4-pro，评审员会看不到截图。

## 最强用法：四个平台串联

原文的建议是评审用最强的模型、构建用更便宜的模型，加上专门的图像和视频模型。你四个平台都有，可以这样分工：

1. **构建**：Claude Code（或 Codex）跑 ai-designer，生成种子、写代码、截图。
2. **评审**：截图交给 Gemini 的 design-critic（视觉理解强，而且和构建者是不同的模型，盲点不同）。
3. **素材**：GPT 或 Gemini 的图像生成出材质图，替换 CSS 渐变。
4. **中文文案**：DeepSeek 按 Deliver 阶段的中文 AI 味清单逐行改写，最后你自己读一遍。

只回传评审意见，不要把代码给评审员。

## 方法论来源与可信度

| 内容 | 依据 |
|---|---|
| 三阶段结构、Technique 1–6 的做法和逐字提示词 | 原文可公开阅读的部分 |
| Technique 7 去 AI 痕迹的视觉和英文文案清单、"咖啡测试"、Morsel 案例的具体元素、Remotion / HeyGen 选择规则 | 原文付费墙之后，来自公开二手摘要，文件里标为"据公开摘要" |
| String Seed of Thought 的原理和效果 | Sakana AI 论文与项目页 |
| 大师透镜（Rams、Ive、Norman、Nielsen、Tschichold、Müller-Brockmann、Vignelli、Bringhurst、Albers、原研哉、Tufte、Maeda、Krug、Buxton、Refactoring UI 等） | 各自的著作与公开言论，由本 skill 转成具体动作 |
| 8 轴骰子映射、内生种子协议的细则、隔离自评减 1 分、"连续两轮提升 < 0.5 就停"与默认 4 轮上限、评审第 5 项"可用性底线"、中文文案 AI 味清单、代码痕迹清单 | 本 skill 的推断和扩展，不是原文内容 |

## 调校

- **方向库**：改 `ai-designer/scripts/seed.py` 里的 `AXES`，再运行 `python3 scripts/seed.py --axes-md` 更新 `references/discover.md` 的选项表。
- **加入你欣赏的设计师**：在 `references/masters.md` 加一行，写清"借用的语法"，同时加进 `AXES` 的"大师透镜"轴。
- **评审标准**：评审提示词在 SKILL.md、critic-prompt.md、design-critic、Claude 子代理、Custom GPT 评审里各有一份，修改时保持一致。通过线 9/10 只写在构建者一侧。

## 参考链接

- 原文：https://www.lennysnewsletter.com/p/how-to-turn-your-ai-into-a-world
- 公开摘要：https://mikareyes.com/ai/8-ai-design-techniques-to-break-safe-mode
- String Seed of Thought：https://sakana.ai/ssot/ ，https://arxiv.org/abs/2510.21150
- Gemini Gems 转 skills：https://support.google.com/gemini/answer/18560919
- Gemini CLI skills：https://geminicli.com/docs/cli/skills/
- ChatGPT / Codex skills：https://learn.chatgpt.com/docs/build-skills
- DeepSeek coding agents：https://api-docs.deepseek.com/guides/coding_agents
- DeepSeek Anthropic API（看图支持）：https://api-docs.deepseek.com/guides/anthropic_api

核对日期：2026-12-09。各平台菜单和命令变化很快，以当时的官方文档为准。

## License

[MIT](LICENSE)
