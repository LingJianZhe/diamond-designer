# 大师透镜库：把设计经典变成 AI 能执行的动作

原则：每位大师只取一个能落成**具体动作或检查**的核心观点，并标明用在流程的哪一步。泛泛的"向大师致敬"对模型没用，具体的语法约束才有用。

大师透镜是**语法参考**，不是临摹对象：借用网格、比例、色彩逻辑和思考方式，不复制任何作品、品牌或标志。

## 方法论框架

| 来源 | 核心观点 | 用在哪 | 变成的动作 |
|---|---|---|---|
| UK Design Council，双钻石模型（2005） | 发散 → 收敛，做两次：先找对问题，再找对方案 | 全流程 | Discover 先发散到 10+ 方向再收敛；Define 先确立方向再打磨 |
| Bill Buxton，*Sketching User Experiences* | 先"做对的设计"，再"把设计做对"；草图要多、要便宜、要可丢弃 | Discover | 方向列表故意不带细节；低保真首屏先于高保真 |
| Anshu Chimala，Lenny's Newsletter 文章 | 随机性外部注入、野心写进提示词、独立评审到 9/10、减法、去 AI 味 | 全流程 | 本 skill 的骨架 |

## 功能与减法

| 来源 | 核心观点 | 用在哪 | 变成的动作 |
|---|---|---|---|
| Dieter Rams，好设计十原则 | 创新、有用、美观、易懂、不打扰、诚实、持久、细致到最后一个细节、环保、尽可能少的设计；"少，但更好" | Deliver 终检 | SKILL.md 3.4 的终检清单就是十原则的可执行版 |
| Jony Ive（*Objectified*，2009 等访谈） | 真正的简洁是在复杂中建立秩序，不只是去掉装饰；人能感受到看不见之处的用心 | Define、Deliver | 减法删到"秩序显现"为止；空状态、错误态、窄屏、代码整洁都算"看不见之处" |
| 深泽直人 & Jasper Morrison，Super Normal | 最好的东西往往看起来很普通，经得起长期使用 | Deliver | 优先原生组件；拒绝为了"有设计感"而自绘 |
| John Maeda，*The Laws of Simplicity* | 深思熟虑的删减；减去显而易见的，加上有意义的 | Deliver | 删完再问："留下的东西里，哪个最有意义？把它放大。" |
| Steve Krug，*Don't Make Me Think* | 别让用户思考；删掉一半的字，再删一半 | Deliver 文案 | 文案减半两次；首屏 5 秒测试 |

## 交互与可用性

| 来源 | 核心观点 | 用在哪 | 变成的动作 |
|---|---|---|---|
| Don Norman，*The Design of Everyday Things* | 可发现性；示能与意符（affordance / signifier）、约束、映射、反馈、概念模型；执行鸿沟与评估鸿沟 | 评审第 5 项、终检 | 能点的看起来能点；每个动作有即时反馈；控件位置对应结果；用约束预防错误 |
| Jakob Nielsen，十条可用性启发式 | 系统状态可见、贴近真实世界、用户可控、一致性、防错、识别优于回忆、灵活高效、美观极简、帮助识别和恢复错误、帮助文档 | 终检 | 加载、空、错误三种状态必须设计；不让用户记忆上一屏的信息 |
| Apple Human Interface Guidelines（经典三原则） | 清晰、遵从内容、层次深度 | Define | UI 让位于内容；层级靠真实的空间关系，不靠装饰 |

## 网格、版式与字体

| 来源 | 核心观点 | 用在哪 | 变成的动作 |
|---|---|---|---|
| Josef Müller-Brockmann，*Grid Systems in Graphic Design* | 网格带来客观、清晰的秩序 | Define 构建 | 先定网格（栏数、栏距、基线），所有元素落在网格上；破格要有理由 |
| Jan Tschichold，*Die neue Typographie*（1928） | 不对称的动态平衡比居中对称更有力 | Discover 大胆一步 | "极端不对称 + 大面积负空间"类方向的理论支撑 |
| Massimo Vignelli，*The Vignelli Canon* | 纪律、恰当、少量字体、严格网格、大胆色块 | Define | 全局字体 ≤ 2 种；颜色用大面积色块而非点缀 |
| Robert Bringhurst，*The Elements of Typographic Style* | 字体排印为内容服务；舒适行长 45–75 字符；字号成比例 | Define 构建 | 设定字号阶梯与行长上限；行高随字号调整 |
| Ellen Lupton，*Thinking with Type* | 字母、文本、网格三个层面一起思考 | Define | 检查字距、段落、网格三个层级是否一致 |
| Refactoring UI（Adam Wathan & Steve Schoger） | 先灰度后上色；用字重与颜色建立层级；从多一点留白开始；限定选择（间距、字号用系统） | Define 构建 | 灰度起步；间距只取 4/8/12/16/24/32/48/64…；灰字不放彩底 |

## 色彩与留白

| 来源 | 核心观点 | 用在哪 | 变成的动作 |
|---|---|---|---|
| Josef Albers，*Interaction of Color* | 颜色是最相对的媒介，同一颜色在不同背景上看起来不同 | Define | 在实际背景和相邻色上检查每个颜色，不在色板上孤立地挑 |
| 原研哉，《设计中的设计》《白》 | "空"不是什么都没有，而是能承接意义的容器 | Discover、Deliver | 留白是主角之一；删减后的空白要有方向和比例 |
| Edward Tufte，*The Visual Display of Quantitative Information* | 最大化数据墨水比；避免 chartjunk；小倍数 | 有数据的设计 | 删掉不表达数据的线和底色；多个小图优于一个复杂图 |

## 表现与识别度（Discover 的"大师透镜"轴）

这些是 `scripts/seed.py` 里"大师透镜"轴的来源。用法：把"借用的语法"写进世界 brief。

| 大师 | 借用的语法 |
|---|---|
| Josef Müller-Brockmann | 严格模块网格，客观秩序，无衬线，大面积留白 |
| Jan Tschichold | 不对称动态平衡，强烈的水平与垂直对比 |
| Massimo Vignelli | 极少字体、严格网格、大胆色块、系统化 |
| Dieter Rams / Braun | 功能优先，浅灰与白，颜色只用于信号（一个橙色或绿色） |
| 原研哉 | 白与空，纸的质感，极度克制 |
| Paula Scher | 字体即图像，大量文字构成画面，表现主义排版 |
| Saul Bass | 剪纸几何，强烈剪影，单一象征性图形 |
| Otl Aicher | 系统化象形图，严格的色彩编码，45°/90° 几何 |
| Wim Crouwel | 网格驱动的字形，几何构成 |
| Ettore Sottsass / Memphis | 色彩与形体碰撞，反功能主义的玩味 |
| Susan Kare | 低分辨率下的精确表意，像素级的克制与幽默 |
| Herbert Bayer / 包豪斯 | 基本形（圆、方、三角）与原色，通用性 |
| David Carson | 解构排版、层叠与撕裂；只用于标题层，正文必须可读 |
| 深泽直人 & Jasper Morrison | Super Normal：极普通中的高级感 |
| Edward Tufte | 高信息密度，小倍数，精确而安静 |
| 田中一光 | 日本传统图形与几何现代主义的融合，平涂色块 |

## 调校这份清单

- 想加入你自己欣赏的设计师：在上表加一行，写清"借用的语法"，再加进 `scripts/seed.py` 的 `AXES` 里的"大师透镜"轴，运行 `python3 scripts/seed.py --axes-md` 更新 `discover.md`。
- 一条透镜如果写不出具体的语法（网格、比例、色彩、字体、材质中的至少两项），说明它对模型没有用，不要加。
