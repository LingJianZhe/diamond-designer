#!/usr/bin/env python3
"""
seed.py — 为 AI 设计注入"模型外部"的随机性（Discover 阶段 · 种子字符串）

用法：
  python3 seed.py                 # 打印 1 个 48 字符种子（只给模型做灵感，不进入交付物）
  python3 seed.py --dice          # 种子 + 8 个设计轴的骰子结果
  python3 seed.py --n 3 --dice    # 3 个独立方向，各自一个种子
  python3 seed.py --seed "你粘贴的随机串" --dice   # 用外部随机串（如密码管理器生成）推导
  python3 seed.py --axes-md       # 打印全部轴选项（Markdown），用于没有 shell 的平台手工映射
  python3 seed.py --json --dice   # JSON 输出

映射规则（与 SKILL.md / references/discover.md 一致，没有 shell 时可手算）：
  字符表 ALPHABET = 0-9A-Za-z（共 62 个，索引 0-61）
  第 k 个轴（k 从 0 开始）取种子第 k 个字符的索引，对该轴选项数取模。
  某轴结果与硬约束冲突需要重抽时，用第 k+8 个字符，再冲突用 k+16，依此类推。
  种子中不在字符表里的字符（如 + / =）先剔除再映射。

只依赖 Python 标准库；随机数来自 secrets（操作系统级 CSPRNG），不是模型"想出来的随机"。
"""
import argparse
import json
import secrets
import string
import sys

ALPHABET = string.digits + string.ascii_uppercase + string.ascii_lowercase  # 62 chars
SEED_LEN = 48

AXES = [
    ("参照世界", [
        "瑞士铁路时刻表与站牌", "1970 年代航天任务手册", "日本昭和时代杂志版面", "航海图与潮汐表",
        "植物学标本图鉴", "报纸头版（大标题 + 分栏）", "天文台观测日志", "建筑蓝图与施工图",
        "黑胶唱片封套", "地铁导视系统", "老式科学仪器面板（刻度、旋钮、铭牌）", "早期个人电脑终端（单色 CRT）",
        "博物馆展签与展墙", "气象图与等压线", "邮票与邮戳", "手工印刷的独立小志（zine）",
        "等距视角的微缩城市", "像素艺术游戏的标题画面", "体育赛事计分板", "药品说明书与包装",
        "旅行明信片与行李标签", "带手写批注的食谱卡", "方格纸实验室笔记本", "剧院海报与节目单",
    ]),
    ("大师透镜", [
        "Josef Müller-Brockmann：严格模块网格，客观秩序", "Jan Tschichold《新版式》：不对称的动态平衡",
        "Massimo Vignelli：极少字体、严格网格、大胆色块", "Dieter Rams / Braun：功能至上，色彩只用于信号",
        "原研哉：'白'与空，留白承接意义", "Paula Scher：字体即图像，排版的表现主义",
        "Saul Bass：剪纸几何、强烈剪影、单一象征", "Otl Aicher：系统化象形图与色彩编码",
        "Wim Crouwel：网格驱动的字形与几何", "Ettore Sottsass / Memphis：色彩与形体的反功能主义碰撞",
        "Susan Kare：低分辨率下的精确表意", "Herbert Bayer / 包豪斯：基本形与原色",
        "David Carson：解构排版（只用于标题层）", "深泽直人 & Jasper Morrison：Super Normal，极普通中的高级",
        "Edward Tufte：数据墨水比，信息密度即美", "田中一光：日本传统 × 几何现代主义",
    ]),
    ("色彩策略", [
        "单色 + 一个信号色", "纸白 + 墨黑 + 一个印章红", "双色套印（Risograph 质感，允许轻微错位）",
        "低饱和大地色", "荧光色压在深黑上", "印刷三原色（CMY）直接叠印", "高对比互补色对撞",
        "故意不和谐的配色，再用面积比例驯服", "单一色相的 9 级明度阶", "日晒褪色的旧海报色",
        "夜间优先：深色底 + 低亮度暖色", "包豪斯原色：红黄蓝 + 黑白", "取自一张具体照片的 5 个颜色",
        "专色金属（铜/银）+ 中性灰",
    ]),
    ("字体性格", [
        "巨型衬线 display + 小号无衬线正文", "全等宽（monospace）系统", "窄体 grotesk 全大写标题",
        "几何无衬线 × 古典衬线混排", "单一字族，只靠字重与字号建立层级", "像素/点阵字体做标题",
        "手写体只做少量批注层", "高反差 Didone 时装感", "粗壮 slab serif 工业感",
        "大字距小号大写字母做标签系统", "中文宋体 × 拉丁衬线（东西方编辑感）", "中文黑体 × 等宽数字（数据感）",
    ]),
    ("版式语法", [
        "严格 12 栏网格，所有元素对齐", "极端不对称 + 大面积负空间", "单列长卷，像一封信",
        "杂志拼贴，元素有意重叠", "中心对称的仪式感", "表格/数据密集，像一张时刻表",
        "满版出血大图 + 极少文字", "左右分屏，各讲一个故事", "竖排或旋转 90° 的标题",
        "尺寸极不均匀的模块化格子", "不用卡片：只用细线与留白分隔", "一屏一个想法的分镜式",
        "书页式边栏旁注", "一个巨大的数字或单字作为主视觉",
    ]),
    ("材质与质感", [
        "纸张纤维与印刷颗粒", "胶片颗粒与漏光", "霓虹灯管与夜间反光", "石材 / 清水混凝土",
        "织物与针脚", "3D 黏土 / 软陶", "金属拉丝与刻度", "水彩晕染", "蓝图纸与网格线",
        "真实玻璃折射（用生成图，不用 CSS blur）", "完全无材质的纯平色块", "清晨斜光下的实物摄影",
    ]),
    ("动效性格", [
        "完全静止（零动效也是一种选择）", "机械精确：线性、步进，像翻页时钟", "弹性物理：有质量、有回弹",
        "慢速电影感：长时长、缓入缓出", "滚动驱动：页面随滚动被'组装'", "打字机式逐字显现（只用一次）",
        "只在状态变化时才动", "前中后景分速的视差层次", "循环环境动画：像呼吸、像天气", "手绘逐帧感：故意的不完美",
    ]),
    ("要打破的一条惯例", [
        "导航不在顶部", "首屏没有按钮", "正文字号很大（≥ 24px）", "全页只用一种颜色",
        "不使用任何卡片", "标题不在左上角", "图片先于文字讲故事", "用真实数据代替营销语",
        "页面像一份打印文档，而不是'网站'", "主操作不是按钮，而是一句可点的话",
        "极高信息密度，像金融终端", "让一个元素大到'不合理'", "用时间线而非区块组织页面",
        "完全不用图标",
    ]),
]


def clean(seed: str) -> str:
    return "".join(c for c in seed if c in ALPHABET)


def new_seed(length: int = SEED_LEN) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def roll(seed: str):
    s = clean(seed)
    if len(s) < len(AXES):
        raise ValueError(f"种子在剔除非 0-9A-Za-z 字符后少于 {len(AXES)} 个字符，请换一个更长的随机串")
    out = []
    for k, (axis, options) in enumerate(AXES):
        ch = s[k]
        idx = ALPHABET.index(ch)
        out.append({"axis": axis, "char": ch, "index": idx, "pick": options[idx % len(options)],
                    "reroll_chars": s[k + 8::8][:3]})
    return out


def axes_markdown() -> str:
    lines = ["字符表：`0-9A-Za-z`（索引 0–61）。第 k 轴（从 0 起）= 种子第 k 个字符的索引 mod 选项数；重抽用第 k+8、k+16 个字符。", ""]
    for k, (axis, options) in enumerate(AXES):
        lines.append(f"### 轴 {k}：{axis}（{len(options)} 项）")
        for i, o in enumerate(options):
            lines.append(f"{i}. {o}")
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description="生成设计种子字符串并可选地掷设计骰子")
    p.add_argument("--n", type=int, default=1, help="生成几个独立方向的种子")
    p.add_argument("--dice", action="store_true", help="同时输出 8 个设计轴的骰子结果")
    p.add_argument("--seed", type=str, default=None, help="使用外部提供的随机串（仅 --n 1 时有效）")
    p.add_argument("--json", action="store_true", help="JSON 输出")
    p.add_argument("--axes-md", action="store_true", help="打印全部轴选项的 Markdown")
    a = p.parse_args(argv)

    if a.axes_md:
        print(axes_markdown())
        return 0

    seeds = [a.seed] if a.seed else [new_seed() for _ in range(max(1, a.n))]
    results = []
    for s in seeds:
        item = {"seed": s}
        if a.dice:
            item["dice"] = roll(s)
        results.append(item)

    if a.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    for i, r in enumerate(results, 1):
        if len(results) > 1:
            print(f"=== 方向 {i} ===")
        print(f"SEED: {r['seed']}")
        if a.dice:
            for d in r["dice"]:
                print(f"  {d['axis']}（'{d['char']}'→{d['index']}）: {d['pick']}")
        print()
    print("提醒：种子只用于灵感。不要把它写进设计、文案或代码注释。骰子结果是起点，不是命令；与硬约束冲突时只重抽那一轴。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
