# Define 详解：截图、模型串联与生成素材

SKILL.md 阶段 2 的展开。评审提示词本身见 `critic-prompt.md`。

## 1. 截图

评审只看截图，所以截图质量决定评审质量。

```bash
# Playwright（推荐）
npx playwright screenshot --viewport-size=1440,900 file:///绝对路径/index.html shot-desktop.png
npx playwright screenshot --viewport-size=1440,900 --full-page file:///绝对路径/index.html shot-full.png
npx playwright screenshot --viewport-size=390,844 file:///绝对路径/index.html shot-mobile.png

# Chrome / Chromium 无头模式（Linux 容器里可能要加 --no-sandbox）
chromium --headless --screenshot=shot-desktop.png --window-size=1440,900 file:///绝对路径/index.html
```

```powershell
# Windows PowerShell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --screenshot="$PWD\shot-desktop.png" --window-size=1440,900 file:///E:/路径/index.html
```

- 截图前等字体、图片和动画加载完成。有入场动画时，截"动画结束后"的状态。
- 有关键交互状态（展开、悬停、空状态）时，各截一张，标明"第 N 张是什么状态"，不加其他解释。
- 浏览器里**逐帧检查** shader、3D 和视频，截图只能看到一帧。
- 没有截图能力：请用户截图后粘贴；或者让用户把预览链接给评审员。

## 2. 模型串联

原文的做法：只在评审上用大模型，用更便宜的模型实现。评审只占不到 10% 的输出 token，但决定了质量上限。

推荐的串联组合（以你手上有的为准）：

| 构建者 | 评审员 | 素材 |
|---|---|---|
| Claude（前端代码强） | Gemini（视觉理解强）或另一个 Claude 子代理 | GPT 图像 / Gemini 图像 |
| GPT / Codex | Claude 或 Gemini | GPT 图像生成 |
| Gemini | Claude 或 GPT | Gemini 图像 / 视频 |
| DeepSeek | 任何能看图的模型 | 交给 GPT / Gemini 生成 |

跨平台手工串联（没有 API 时也能做）：在平台 A 构建 → 截图 → 粘贴到平台 B 的 `design-critic` 新对话 → 把评审意见原样贴回平台 A。注意只回传评审意见，不要把平台 A 的代码给平台 B。

## 3. 图像生成：让每张图干活

原文提示词（逐字）：

> Add more personality using image generation. Consider shaders or 3D effects in combination with images

**图像的四种"活"**：材质（纸、石、金属的质感）、空间（让页面有景深和场所感）、氛围（光线、时间、天气）、状态（展示产品在某个时刻的样子）。一张图如果四样都不干，删掉。

**提示词模板：**

```
主体：【具体物体或场景】
媒介与质感：【来自方向卡，如"Risograph 双色印刷，轻微错位，纸张纤维可见"】
光线与镜头：【如"清晨低角度侧光，50mm，浅景深"】
色板：【方向卡里的 3–5 个色值】
构图：【主体位置，并在【左/上】留出 40% 负空间放标题】
画幅：【16:9 / 4:5 / 1:1】
禁止：画面中出现任何文字、logo、水印；通用的科技感蓝紫光
```

原文案例（据公开摘要）：日晷从一个扁平图形变成立在生成的黎明山景之上。版式没变，变的是材质。

## 4. 视频生成：只用两种

原文提示词（逐字）：

> Can you replace the image on this page with a looping video clip that does something more interesting?
>
> Build a demo page for a suitcase that uses a video model to create interactive transitions between a couple of screens.

1. **动态图形**：可循环、背景可抠除、能像图片一样叠进 UI 的短视频。
2. **状态转场**：在两张产品静帧之间插值（例如行李箱合上 → 打开 → 装满），让滚动进度驱动视频播放进度，代替 CSS 淡入淡出。

工具选择（据公开摘要）：用 fal.ai 这类聚合平台挑当前最好的视频模型；页面本身就是视频时用 Remotion 写代码生成；需要真人口播时才用 HeyGen 这类工具。

## 5. API key 卫生

- 单独为智能体建一个 key，设置严格的花费上限，随时可以吊销而不影响其他工作。
- 存进 gitignored 文件，例如 `.env.agents`。
- 在 `AGENTS.md` / `CLAUDE.md` 里写明：这些 key 仅供开发，不得进入发布产物。
- 不要把 key 粘贴进聊天。
- 有 ChatGPT 订阅时，可以通过 Codex CLI 走订阅额度生成图像，不必单独开 API key。

## 6. Define 阶段的大师检查

评审员管"美不美、像不像 AI"。构建者自己在每轮修改时再过一遍这些（来源见 `masters.md`）：

- **网格**（Müller-Brockmann）：所有元素都能落在同一套网格上吗？打破网格的地方是故意的吗？
- **字体**（Bringhurst、Vignelli）：字体不超过 2 种；行长 45–75 字符；字号来自一套阶梯，而不是随手写的值。
- **色彩**（Albers）：颜色是相对的。在实际背景上检查每个颜色，而不是在色板上。
- **层级**（Refactoring UI）：先用字重和颜色区分主次，最后才动字号；灰色文字不要放在彩色背景上。
- **信号**（Norman）：能点的看起来能点；每个动作都有反馈。
