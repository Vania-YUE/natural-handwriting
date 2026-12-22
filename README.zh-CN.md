# Natural Handwriting · 自然手写动画

[English](README.md) · [安装](#安装) · [下载交互演示](https://github.com/Vania-YUE/natural-handwriting/releases/latest/download/privet.html)

这是一个让文字逐笔写出来的 Codex 技能。给出原文、语言和喜欢的风格，Codex 会寻找合适的手写体，查阅范写，描出运笔轨迹，再制作可交互的书写动画。

![俄语 Привет 的手写动画，从大写 П 的回环写到 т 上方的最后一横](demo/privet.gif)

**Привет** 在俄语里是“你好”。留意大写 **П** 的回环、词中连续的小写字母，以及末尾回笔补上的 **т** 上横。这十段笔路根据演示字体设计，展示一种俄语签名写法。

下载 HTML 后用浏览器打开，悬停、轻触或聚焦后按回车都能重播。鼠标移开后仍会写完。开启系统“减少动态效果”后保留静态字样。演示可离线使用。

## 安装

### 让 Codex 安装

把下面一行发给 Codex，使用 [skill-installer](https://github.com/openai/skills/tree/main/skills/.system/skill-installer) 安装。

```text
$skill-installer 请从 https://github.com/Vania-YUE/natural-handwriting/tree/main/skills/natural-handwriting 安装这个技能。
```

安装后重启 Codex，输入 `$natural-handwriting` 选择技能。

### 手动安装

1. [下载 natural-handwriting.zip](https://github.com/Vania-YUE/natural-handwriting/releases/latest/download/natural-handwriting.zip) 并解压。
2. 将其中的 `natural-handwriting` 文件夹复制到 `$CODEX_HOME/skills/`。默认路径在 macOS 和 Linux 上为 `~/.codex/skills/`，在 Windows 上为 `%USERPROFILE%\.codex\skills\`。
3. 确认文件路径为 `skills/natural-handwriting/SKILL.md`，保留同级的 `assets/`、`references/`、`scripts/` 和 `agents/`，然后重启 Codex。

如果只给一个项目用，将[技能目录](skills/natural-handwriting/)放进项目根目录的 `.agents/skills/` 即可。同一项目选一种安装方式，避免重复显示。

## 直接试用

**生成独立动画**

```text
$natural-handwriting 把「Привет」写成自然的俄语连笔签名。
找一款允许嵌入的手写体，核对字母连接，加入轻重缓急和提笔停顿。
给我可离线打开的 HTML 和能继续修改的笔画数据。
```

**接入已有网站**

```text
鼠标移到网站左上角的文字标志时，让它像有人执笔一样逐笔写出来。
保留现在的字体和对齐方式。鼠标移开后继续写完，中途再移入不要重新写。
```

**做笔顺教学**

```text
$natural-handwriting 演示汉字「十」的书写过程，按中国大陆教学规范核对笔顺并给出出处。
两笔之间略停，横画经过交叉点时不要提前露出竖画。
```

描述逐笔成字、签名回放或运笔节奏时，Codex 可以自动选择这个技能。正在调整手写动画时，也可以直接说“最后一笔收慢一点”。仅换字体、识别手写文字、电子签署、逐字打字机效果等任务不在默认触发范围。需要指定技能时，直接加 `$natural-handwriting` 最可靠。

## 不用 Codex 也能重现演示

下载或克隆完整仓库，在仓库根目录执行下面的命令。需要 Python 3.10 及以上版本和现代浏览器。FontTools 只用于可选的字符覆盖检查。Windows 可以把 `python3` 换成 `py -3`。

```sh
python3 skills/natural-handwriting/scripts/preview.py demo/privet.json --font demo/privet.woff2 --license demo/OFL.txt --out proof.html
```

用浏览器打开 `proof.html`。脚本不会覆盖已有文件，再次生成时请用新文件名。把命令末尾的 `--out proof.html` 换成 `--guide --out grid.html`，即可查看坐标网格和笔画编号。

### 换成你自己的文字

1. 在新 JSON 里填写 `text`、`lang`、`dir`，将 `strokes` 设为空数组。另选一款允许嵌入的字体。示例字体只包含 **Привет** 用到的字形。
2. 用新计划和新字体生成网格，观察排版后的整词。根据对应语言、地区和书体的范写，在字号为 100 的坐标系内沿运笔方向描出中心线。
3. 参考 [privet.json](demo/privet.json)。`d` 为 SVG 路径，`width` 为显墨宽度，`ms` 为书写时长，`gap` 为本笔开始前的停顿，后两项单位都是毫秒。交叉处可用 `clip` 防止漏墨。未指定缓动时，播放器根据路径弯曲程度调速。
4. 重新出样，打开 `proof.html#coverage` 并刷新，与原字形对照。要放入网站时，可以继续让 Codex 接入实际组件。

渲染器按已编排的路径播放。单独替换文字无法从字体中推导正确笔顺。教学用字需要核对当地规范，个性签名则要区分范字依据和设计取舍。详见[查证写法](skills/natural-handwriting/references/writing.md)和[制作与验收](skills/natural-handwriting/references/motion.md)。

## 来源与授权

俄语字形参考 [Middlebury 俄语手写教材](https://www.middlebury.edu/institute/sites/default/files/2021-01/Russian-handwriting-and-pronounciation-guide.pdf)。演示字形来自 [Great Vibes](https://github.com/googlefonts/great-vibes) 的重命名子集，单独遵循 [SIL OFL 1.1](demo/OFL.txt)。技能、代码、文档和原创笔路采用 [MIT 许可证](LICENSE)。
