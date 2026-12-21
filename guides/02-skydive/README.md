# Skydive：开口说，让 AI 实时操控电脑

**中文** · [English](README.en.md)

**Kevin Meow’s AI Playbook · 第 01 集《一爪没动》**　｜　入门示例：用语音给 PPT 柱状图改色

老板说「改成蓝色」，Kevin 刚吸了一口冰美式，又听到一句「还是橘色」。两只爪子都捧着咖啡，谁来改 PPT？

[Skydive](https://openai.com/index/meet-skydive/) 是 ChatGPT 桌面应用里的一项功能。**你边说，它边动手，直接帮你操作电脑上的 App。** 获得授权后，它能看着屏幕找按钮、点菜单、输入文字。你一句话还没说完，它可能已经开始操作了。要是它选错了，你可以随时插话纠正它。「等一下，选右边那张图。」

这首歌的灵感，其实来自我用 Skydive 操作音乐创作工具 **Suno** 的经历。这一集先试个最简单的操作，给 PPT 里的三根柱子改个颜色。它跟得上老板改口的速度吗？能不能准确选中三根柱子，连标题和数字都不碰？

![改色目标示意图。三根柱子从灰色变为蓝色再变为橘色，周一到周三仍是 2、4、6](assets/color-test.svg)

> **先看图，再动手。** 图中是预期效果，MV 里的改稿是动画。本文依据 2026 年 12 月 21 日查阅的产品文档编写，尚未在两款工具里逐步实测这套 PowerPoint 口令。

[选工具](#选工具) · [做一页练习稿](#做一页练习稿) · [三句口令](#三句口令) · [用 Python 核对图表](#用-python-核对图表) · [排查问题](#排查问题)

## 从一句话到一次点击

Skydive 会把实时音频和屏幕画面传给模型。你说「右边那张」时，模型可以结合眼前的画面判断你指的是哪个对象，再操作鼠标或键盘。你也能看着屏幕上的变化，随时调整下一步。

<details>
<summary><b>技术细节 · 从看见画面到点击，究竟快了多少？</b></summary>

[OpenAI 的速度测试](https://openai.com/index/meet-skydive/)测的是屏幕出现新信息后，模型据此做出点击的响应速度。与同一模型在原有 ChatGPT 电脑操作功能中的表现相比，Skydive 默认档（Default）快约 17 倍，最快档（Fastest）快约 26 倍。这个数字只衡量单次响应，整份 PPT 要改多久还取决于操作步骤和 App 的加载时间。

</details>

![桌面操作示意图。语音或文字输入，定位整个数据系列，修改填充色，人工检查再继续](assets/control-loop.svg)

让桌面助手改 PPT，最容易说漏的是**改哪个对象**。同一句「改成蓝色」，选中图表区会改背景，选中数据点只会改一根柱子。这里要选的是整个数据系列（Series）。

想知道卡在哪一步，先**打字定位**，再**开口改色**。如果说话时出错，把相同的指令打出来再试一次。这样可以分辨问题更可能出在语音识别、屏幕定位，还是实际点击。

## 选工具

| 你手边有什么 | 怎么开始 | 点错了怎么停 |
| --- | --- | --- |
| ChatGPT 桌面端有 Skydive | 打开侧栏底部的 **Skydive**，先打字让它指出位置 | 点 **Stop**。要停止监听，再关麦克风 |
| Apple 芯片的 Mac，想自己选模型 | 用 **Freefall** 的 Guide 找控件，再用 Dry-run 预览 | 一秒内连按两次 **Esc** |

只开练习副本，关掉工作窗口和通知。先看清工具能看到哪块屏幕、能控制哪些应用，再给权限。即使指令里写了「别点」，也请留意光标。

<details>
<summary><b>A · ChatGPT Skydive</b>　查看入口、权限和额度</summary>

1. 打开 [ChatGPT 桌面应用](https://chatgpt.com/download/)（Mac 或 Windows）。Mac 需要 macOS 26 或更新版本。若同时装了 Classic，打开名为 ChatGPT 的应用。
2. 在侧栏底部、头像旁找 **Skydive**。找不到就核对账号和工作区，更新应用并彻底退出后重开。
3. 按提示设置。Mac 的屏幕录制权限让它看见界面，控制权限让它点击和输入。先用文本框，需要说话时再开麦克风。它可能在你说完前就开始动作，所以先说限制，再说动作。
4. 用完关麦克风。Mac 上点 × 只会最小化，可从 Dock 退出。后台监听也可能消耗额度。

**资格与费用**　个人 Pro 100、200、500 在欧洲经济区、英国和瑞士以外包含此功能。Business Premium 席位适用于 ChatGPT 可用地区。用量与 ChatGPT Work 和 Codex 共享。符合条件的 Plus 和 Business Standard 用户有分批开放的限时体验，默认速度下每周最多 60 分钟，至 2027 年 1 月 2 日太平洋时间上午 10 点结束。Plus 仍受上述地区限制。

[官方设置、资格与试用说明](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) · [Pro 价格](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers) · [官方演示](https://openai.com/index/meet-skydive/)

</details>

<details>
<summary><b>B · Freefall v0.3.0</b>　查看本地模型、语音和执行模式</summary>

[Freefall](https://github.com/walidboulanouar/freefall) 是独立的 MIT 开源项目。以下按 Mac 版说明，需要 Apple 芯片和 macOS 14 或更新版本。[v0.3.0 安装包](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0) 尚无 Apple Developer ID 签名。无法确认来源或设备由单位管理时，先跳过安装，保留系统安全设置。

1. **选模型。** 免密钥 Demo 运行预设动作。要识别自己的幻灯片，请配置能看图的模型。选 Local 时，按引导用 [Ollama](https://ollama.com/) 准备模型，v0.3.0 默认推荐 Qwen3-VL 4B。使用云端模型或语音服务可能另收费。
2. **分开试三种模式。** 先按需授予屏幕录制和辅助功能权限。用 Guide 提问「在哪里改色」，用 Dry-run 预览第二句口令。确认指向练习稿后，在设置里允许 Drive，再切到 Drive 重发改色口令。

   | 模式 | 会做什么 |
   | --- | --- |
   | Guide | 指出位置或解释步骤，不点击、不输入 |
   | Dry-run | 预览要执行的动作，不向应用发送实际输入 |
   | Drive | 操作鼠标和键盘，按界面提示确认 |

3. **接入语音。** 看输入框下方的快捷键，按住说话，松开发送。想让语音留在 Mac 上，可按[项目说明](https://github.com/walidboulanouar/freefall#voice-that-stays-on-your-mac)配置本机 Whisper 服务，在 Settings → Voice 选用本地转写。中文要配多语言模型。

**本地转写能保护什么？** 它处理的是麦克风音频。如果负责看屏幕和规划动作的模型在云端，截图和转写文字仍可能发到云端。请分别检查语音和视觉模型的配置。

[项目界面示例](https://github.com/walidboulanouar/freefall/blob/main/assets/freefall-app-popover-light.png) · [使用说明和模式对照](https://github.com/walidboulanouar/freefall#readme)

</details>

## 做一页练习稿

1. 在 PowerPoint 新建一页空白幻灯片，选「插入 → 图表 → 柱形图 → 簇状柱形图」。用可编辑图表，别粘贴截图。
2. 在数据表里从 **A1** 开始粘贴下面四行，或复制 [coffee-breaks.tsv](coffee-breaks.tsv) 的内容。清除多余示例行列，把图表数据范围限定为 **A1:B4**。
3. 把图表标题设为 **Coffee breaks**，三根柱子统一填灰，图表居中。保存原稿，另存一份副本供助手操作。

```text
Day	Coffee breaks
Mon	2
Tue	4
Wed	6
```

## 三句口令

### 1 · 先找对三根柱子

先打字发送这句。等它指出目标，再看下图。

```text
先不要点击。只看当前 PowerPoint 练习稿，指出在哪里能一起改 Coffee breaks 三根柱子的填充色。找不到数据系列就停下。
```

![左边只选中周二的数据点，右边选中三根柱子的整个数据系列。青色标记表示选区](assets/selection.svg)

青色圆点示意选区，各版本的实际标记可能不同。看格式窗格的对象名称更稳妥。显示「数据点」时只会改一根，看到「数据系列」再继续。

### 2 · 改成蓝色

如果用 Freefall，先在 Dry-run 看目标，再切到 Drive 执行。用 Skydive 时留意光标落在哪个窗口。

```text
只操作当前页的 Coffee breaks 图表。保留数据、标题、大小和位置。把整个数据系列的三根柱子填充为蓝色。改完停下，不保存、不分享。
```

三根柱子都蓝了、背景没变，才发下一句。如果只有一根变蓝，先停止，手动撤销这次改色，重新确认选区。

### 3 · 还是橘色

```text
只改刚才那三根柱子的填充色。这次用橘色，其他都不动。改完停下。
```

**现在亲自核对一次。** 选中图表，打开「图表设计 → [编辑数据](https://support.microsoft.com/en-us/powerpoint/change-the-data-in-an-existing-chart)」。从上到下应为 `Mon 2`、`Tue 4`、`Wed 6`。只看柱子的高低会漏掉一种错误。如果数值全翻倍，纵轴也跟着自动缩放，三根柱子的相对高度仍然一样。

<details>
<summary><b>加练 · 再大一点，再小一点，往左一点，撤回！</b></summary>

每次只发一行，检查完再继续。

| 口令 | 看哪里 |
| --- | --- |
| 等比例放大整张图表，别超出幻灯片。 | 图表外框变大，页面缩放比例不变 |
| 再把图表缩小一点，保持在页面内。 | 记下图表左边缘的位置 |
| 把整张图表往左平移一点，大小不变。 | 右侧留白变宽 |
| 只撤销刚才的左移一次，然后停下。 | 左边缘复位，柱子仍为橘色 |

一次移动可能拆成多个操作。一次撤销未复位时，先检查位置，别让助手连续撤销。

</details>

## 用 Python 核对图表

可选步骤，适合想把检查过程重复跑几次的人。把练习副本另存为 `after.pptx`，将 [check_chart.py](check_chart.py?raw=1) 下载到同一目录。在该目录打开终端，用 Python 3.9 或更新版本运行，无需安装第三方包。

```bash
python3 check_chart.py after.pptx
```

脚本只在本机读取文件。它打开 PPTX 压缩包，找到 `ppt/charts/chart*.xml`，按数据点索引配对类别缓存（`strCache`）和数值缓存（`numCache`），逐行对照练习数据。

```text
OK  Mon=2  Tue=4  Wed=6
```

如果周二的数值变成了 8，输出会指出差异。

```text
DIFF  第 3 行应为 Tue=4，缓存为 Tue=8
```

返回码为 `0` 表示缓存匹配，`1` 表示有差异，`2` 表示无法核对。脚本仅针对本练习的一张图、一个系列、三个数据点。**缓存可能滞后**，仍要打开「编辑数据」核对源表。颜色、标题和位置也要自己看。

## 排查问题

| 现象 | 下一步 |
| --- | --- |
| 找不到 Skydive | 核对账号、工作区、系统版本及上方资格说明，更新后重开应用 |
| 找得到按钮但没有点击 | 确认刚才是否只要求指路，再检查控制权限和 Freefall 的模式 |
| 打字有效，说话却出错 | 检查麦克风、转写语言和识别出的文字，尤其是「橘色」和「撤回」 |
| 整张图表背景变色 | 可能选中了图表区。停止、撤销，重新选数据系列 |
| 数据也变了 | 停止操作，从原稿重新复制，避免把错误写回原文件 |

反馈时请附系统、工具版本、模型、口令和实际结果，隐去个人信息、工作资料及密钥。
