# Natural Handwriting · 自然手写动画

[English](README.md) · [三语演示](#演示效果) · [安装方式](#安装方式) · [直接试用](#直接试用) · [本地复现](#不用-agent-也能本地复现)

一个高兼容性的跨平台 **Agent Skill**，让文字像真人执笔一样一笔一笔写出来——原生打通 **英语、中文、俄语** 及多语种签名与书法动效，开箱兼容 **Claude Code、OpenAI Codex、Antigravity、Cursor、Gemini CLI、Windsurf、GitHub Copilot** 等所有支持 [Agent Skills](https://agentskills.io) 标准的 AI Agent。

只需给出文字、语言与风格，Agent 不会用僵硬的横向擦除、空心轮廓描边或逐字淡入糊弄，而是自动筛选允许嵌入的开源手写体、把中文字体裁剪成几 KB 的轻量 `woff2`、核对真实笔顺与连笔规则、沿着中心线编排带弯曲变速与交叉防漏墨（`clip`）的运笔轨迹，最终交付可离线播放的交互式 HTML 或直接接入你的网站组件。

---

## 演示效果

下载或克隆仓库后，直接用浏览器打开 `demo/hello.html`、`demo/nihao.html`、`demo/privet.html` 即可离线体验：悬停、轻触或聚焦按回车都会重播；鼠标移开后仍会写完；开启系统“减少动态效果”后自动保持清晰静态字样。

### 英语签名 · `Hello`

![英语 Hello 手写签名动画：大写 H 舒展回环起笔、自然提笔补横、小写 ello 流畅连写](demo/hello.gif)

**Hello** 采用 [Alex Brush](https://github.com/google/fonts/tree/main/ofl/alexbrush) 的 3.4 KB 重命名子集（SIL OFL 1.1）。留意大写 **H** 舒展的起笔回环与竖画落笔、提笔回补横画时交叉点零漏墨，以及 **e-l-l-o** 轻快的刷笔起落与收尾挑锋。
演示文件：[hello.json](demo/hello.json) · [hello.html](demo/hello.html) · [hello.woff2](demo/hello.woff2)

### 中文签名 · `你好`

![中文 你好 毛笔手写动画：严格按规范笔顺逐笔书写，顿笔缓冲自然，交叉处无提前露墨](demo/nihao.gif)

**你好** 采用 [马善政毛笔楷书 Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 的 1.45 KB 重命名子集（SIL OFL 1.1）。全部 13 笔严格遵循中国大陆[《通用规范汉字笔顺规范》](https://www.moe.gov.cn/jyb_sjzl/ziliao/A19/202103/W020210318300204215237.pdf)，在 `撇点`、`横钩`、`竖钩` 等转折处自动放慢体现顿笔节奏，并通过 `clip` 多边形确保交叉笔画（如 `女`、`子` 中的横画）绝不提前透出。
演示文件：[nihao.json](demo/nihao.json) · [nihao.html](demo/nihao.html) · [nihao.woff2](demo/nihao.woff2)

### 俄语签名 · `Привет`

![俄语 Привет 的手写动画，从大写 П 的回环写到 т 上方的最后一横](demo/privet.gif)

**Привет**（俄语“你好”）采用 [Great Vibes](https://github.com/google/fonts/tree/main/ofl/greatvibes) 的 7.7 KB 重命名子集（SIL OFL 1.1）。留意大写 **П** 的回环减速、词中连绵的小写连笔，以及收尾回笔补上的 **т** 上横。
演示文件：[privet.json](demo/privet.json) · [privet.html](demo/privet.html) · [privet.woff2](demo/privet.woff2)

---

## 安装方式

仓库同时符合开放的 [Agent Skills](https://agentskills.io) 目录规范（`skills/natural-handwriting/SKILL.md`）、提供 Claude Code 原生插件清单（`.claude-plugin/`），并保留 OpenAI Codex 界面配置（`agents/openai.yaml`）。

### 一行命令通用安装（推荐 · 适配主流 Agent）

支持 **Claude Code、Codex、Antigravity、Cursor、Gemini CLI、Windsurf、GitHub Copilot、OpenCode** 等：

```sh
npx skills add Vania-YUE/natural-handwriting
```

### 各主流 Agent 安装对照

| 主流 Agent | 安装方式 / 目录路径 | 触发方式 |
| :--- | :--- | :--- |
| **Claude Code** | `/plugin marketplace add Vania-YUE/natural-handwriting`<br>`/plugin install natural-handwriting@natural-handwriting`<br>（或将 `skills/natural-handwriting` 复制到 `~/.claude/skills/` 或项目 `.claude/skills/`） | 自然语言自动触发，或 `/natural-handwriting` |
| **OpenAI Codex** | `$skill-installer install https://github.com/Vania-YUE/natural-handwriting/tree/main/skills/natural-handwriting`<br>（或复制到 `~/.codex/skills/` 或项目 `.agents/skills/`） | 自然语言自动触发，或 `$natural-handwriting` |
| **Antigravity** | 将 `skills/natural-handwriting` 复制到项目 `.agents/skills/` 或全局 `~/.gemini/config/skills/` | 自然语言自动触发 |
| **Cursor** | 将 `skills/natural-handwriting` 复制到项目 `.agents/skills/`、`.cursor/skills/` 或全局 `~/.cursor/skills/` | 自然语言自动触发 |
| **Gemini CLI** | 将 `skills/natural-handwriting` 复制到项目 `.gemini/skills/` 或全局 `~/.gemini/skills/` | 通过 `activate_skill` 自动触发 |
| **手动 / 其他 Agent** | 克隆仓库或下载 Release 压缩包，将 `skills/natural-handwriting/`（保持同级 `SKILL.md`、`assets/`、`references/`、`scripts/`、`agents/` 完整）放入对应技能目录 | 在提示词中提及 `natural-handwriting` |

> 同一项目选全局或项目目录中的一种即可，避免重复识别。

---

## 直接试用

**中文手写签名动画**

```text
用 natural-handwriting 把「春风十里」写成自然的中文毛笔手写签名动画。
核对笔顺，选一款可嵌入的开源书法字体并裁剪成轻量 woff2，交叉处不要提前漏墨，给我可离线打开的 HTML 和可编辑笔画 JSON。
```

**英语连笔签名动画**

```text
用 natural-handwriting 把「Alex Rivera」做成丝滑的英文手写连笔签名动画。
选一款优雅的开源手写体，注意大写花体起笔、字母连写和后补 i 点，输出离线 HTML 和笔画数据。
```

**俄语连笔签名动画**

```text
用 natural-handwriting 把「Привет」写成自然的俄语连笔签名。
找一款允许嵌入的手写体，核对字母连接，加入轻重缓急和提笔停顿，给我离线 HTML 和笔画数据。
```

**接入已有网站字标**

```text
鼠标移到网站左上角的文字标志时，让它像有人执笔一样逐笔写出来。
保留现在的字体和对齐方式，鼠标移开后继续写完，中途再移入不要重新写，并尊重系统“减少动态效果”设置。
```

**规范笔顺教学**

```text
用 natural-handwriting 演示汉字「十」的书写过程，按中国大陆教学规范核对笔顺并给出出处。
两笔之间略停，横画经过交叉点时不要提前露出竖画。
```

描述逐笔成字、签名动效、毛笔笔顺或运笔节奏时，主流 Agent 都会自动触发此技能；调整已有动画时也可以直接说“最后一笔收慢一点”。仅换静态字体、OCR 识别、电子签署、逐字打字机效果不在默认触发范围。

---

## 不用 Agent 也能本地复现

克隆仓库并在仓库根目录运行以下命令。仅需 **Python 3.10+** 标准库与现代浏览器；`fontTools` 为可选依赖（用于字符覆盖检查与字体子集裁剪）。Windows 可将 `python3` 换为 `py -3`。

```sh
# 英语 · Hello
python3 skills/natural-handwriting/scripts/preview.py demo/hello.json --font demo/hello.woff2 --license demo/OFL-AlexBrush.txt --out hello-proof.html

# 中文 · 你好
python3 skills/natural-handwriting/scripts/preview.py demo/nihao.json --font demo/nihao.woff2 --license demo/OFL-MaShanZheng.txt --out nihao-proof.html

# 俄语 · Привет
python3 skills/natural-handwriting/scripts/preview.py demo/privet.json --font demo/privet.woff2 --license demo/OFL.txt --out privet-proof.html
```

- 加上 `--guide` 可生成 100 单位坐标网格与带编号的红线笔路。
- 打开 `<proof>.html#coverage` 并刷新，即可与静止原字对比完整覆盖度。
- 脚本默认拒绝覆盖已有文件；迭代覆盖时可显式加 `-f` / `--force`。

### 换成你自己的文字

1. 新建 JSON，填入 `text`、`lang`、`dir` 和空的 `strokes: []`，并准备允许嵌入的字体（仓库自带的 `.woff2` 仅为对应演示文字的轻量子集）。
2. 先用 `--guide` 生成网格，在浏览器中查看实际排版。
3. 参考 [hello.json](demo/hello.json)、[nihao.json](demo/nihao.json)、[privet.json](demo/privet.json)，按真实书写顺序为每一段运笔编写开放 SVG 中心线（`d`），按需调整 `width`、`ms`、`gap` 与交叉防漏墨 `clip`。
4. 去掉 `--guide` 重新生成样片，核对 `#coverage` 与实机动画。更多选字、子集裁剪与验收细节见 [文字与证据](skills/natural-handwriting/references/writing.md) 和 [制作与验收](skills/natural-handwriting/references/motion.md)。

---

## 来源与授权

- **技能、脚本、文档与原创笔路**：[MIT 许可证](LICENSE)。
- **英语演示（`Hello`）**：[Alex Brush](https://github.com/google/fonts/tree/main/ofl/alexbrush) 重命名子集，遵循 [SIL OFL 1.1](demo/OFL-AlexBrush.txt)。
- **中文演示（`你好`）**：[马善政毛笔楷书 Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 重命名子集，遵循 [SIL OFL 1.1](demo/OFL-MaShanZheng.txt)；笔顺核对依据[《通用规范汉字笔顺规范》](https://www.moe.gov.cn/jyb_sjzl/ziliao/A19/202103/W020210318300204215237.pdf)。
- **俄语演示（`Привет`）**：[Great Vibes](https://github.com/google/fonts/tree/main/ofl/greatvibes) 重命名子集，遵循 [SIL OFL 1.1](demo/OFL.txt)；字形参考 [Middlebury 俄语手写教材](https://www.middlebury.edu/institute/sites/default/files/2021-01/Russian-handwriting-and-pronounciation-guide.pdf)。
