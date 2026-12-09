# 各运行环境怎么执行这套流程

给模型自己看的运行说明：先认出你在哪个环境，再按对应的做法执行种子、截图、评审和素材生成。命令写法以各工具当前版本的 `--help` 为准（本文件核对于 2026-12）。

## Claude Code（含用 DeepSeek 等第三方模型驱动的 Claude Code）

- **种子**：`python3 <skill 目录>/scripts/seed.py --dice`
- **截图**：`npx playwright screenshot --viewport-size=1440,900 --full-page file:///…/index.html shot.png`
- **评审**：用子代理（Task / Agent 工具）。子代理的提示只包含 `critic-prompt.md` 里的评审提示词，加一句"请读取并评审这些截图：<路径>"。不要传任何代码、方向卡或历史评审。如果用户安装了 `design-critic` 子代理（随安装包分发的 `platforms/claude/agents/design-critic.md`），直接调用它。
- **模型串联**：评审子代理用最强的模型；构建可以用更快的模型。本机装了 Gemini CLI 或 Codex CLI 时，可以把评审交给它们（见下文），换一双不同模型的眼睛。
- **DeepSeek 驱动时**：子代理模型要选 `deepseek-flash`，它能接收图片；`deepseek-v4-pro` 会把图片替换成"[Unsupported Image]"，看不到截图。视觉评审能力仍建议交给另一个平台的视觉模型。

## claude.ai（网页 / 桌面 / 手机 App）

- **种子**：有代码执行时用 Python 的 `secrets` 生成；否则执行内生种子协议，或请用户粘贴。
- **预览**：HTML / React 用 Artifact 预览。
- **评审**：网页对话里没有子代理。请用户新开一个对话，加载 `design-critic` skill，粘贴截图，再把评审意见原样贴回来。用户不在场时只能做"隔离自评"，并注明降级。

## Codex CLI / ChatGPT

- **Codex CLI 种子与截图**：同 Claude Code，用 shell 执行。
- **Codex CLI 评审**：用子代理；或开一次性进程：`codex exec --ephemeral --image shot.png "<评审提示词>"`。
- **ChatGPT 对话**：用代码执行（Python `secrets`）生成种子；用 Canvas 预览 HTML；用自带图像生成做素材。评审请用户新开对话，使用"设计评审"GPT 或 `design-critic` skill。
- **素材**：ChatGPT / Codex 自带图像生成，优先用它代替 CSS 渐变。

## Gemini CLI

- **种子与截图**：同 Claude Code。
- **评审**：用子代理；或开一次性进程：`gemini -p "<评审提示词> @shot.png"`。
- **Gemini 适合做评审员**：多模态理解强，适合作为其他平台构建结果的评审。

## Gemini App（网页 / Mac）

- 个人账号的 Gems 已转为 skills（2026-11-17 只读，2026-12-17 删除）。在 Customize > Skills 里导入本 SKILL.md。
- skills 目前不能和 Canvas 一起用。要在 Canvas 里构建，用安装包里的 `platforms/gemini/canvas-prompt.md` 作为对话第一条消息。
- **种子**：请用户粘贴，或执行内生种子协议。
- **评审**：新开对话，输入 `/design-critic` 加载评审 skill，粘贴截图。

## DeepSeek

- **网页版**：没有自定义指令，把安装包里的 `platforms/deepseek/system-prompt.md` 作为第一条消息粘贴。没有子代理，评审请新开对话。网页版上传图片的视觉理解能力有限，评审最好交给能看图的模型。
- **API**：把同一份内容作为 system prompt。Discover 阶段如果用非思考模式，temperature 可设 1.3–1.5（DeepSeek 官方对创意写作建议 1.5）；写代码时降到 0–0.7（官方对编程建议 0.0）。
- **在 Claude Code / OpenCode 里用 DeepSeek 模型**：本 skill 原样可用，注意上面 Claude Code 一节关于 `deepseek-flash` 看图的说明。
- **思考模式**：种子推导、方向发散、评审意见归因这几步最受益于深度思考；纯写代码时可以关掉思考以提速。

## 没有任何截图手段时

1. 请用户截图粘贴（最好）。
2. 请用户把预览链接或截图转给另一个平台的评审员。
3. 降级：构建者先用三句话描述"看得见的样子"，再自评，分数减 1，并在交付时注明"降级评审"。
