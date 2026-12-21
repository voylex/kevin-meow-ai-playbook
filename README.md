# Kevin Meow’s AI Playbook 🐾

**中文** · [English](README.en.md) · [Episode 01 in English →](guides/01-skydive/README.en.md)

硅谷打工喵 Kevin 把上班遇到的麻烦唱成歌。这里收录每首歌背后的 AI 小实验，附上能直接拿来试的指令、数据和检查方法。

## 第 02 集 · 我又没撞车

### [用 Grok 问车险，怎么比才知道省了多少？](guides/02-grok-auto-insurance/README.md)

Kevin 拿到了便宜 600 美元的报价。先别开罐头，看看碰撞险自付额有没有变。用中英文话术排练询价，再拿两份书面报价核对保障。金额为剧情示例，尚未实测电话询价。

[空白比价表](guides/02-grok-auto-insurance/quotes.tsv?raw=1) · [示例数据](guides/02-grok-auto-insurance/example.tsv) · [本地检查脚本](guides/02-grok-auto-insurance/check_quotes.py) · [English](guides/02-grok-auto-insurance/README.en.md)

## 第 01 集 · 一爪没动

<a href="guides/01-skydive/README.md"><img align="right" width="132" src="kevin-meow.png" alt="《一爪没动》封面，Kevin 双爪捧着冰咖啡"></a>

### [Skydive：开口说，让 AI 实时操控电脑](guides/01-skydive/README.md)

「改成蓝色。」好嘞！「还是橘色。」……好嘞。

**ChatGPT Skydive** 能跟着你的口令，实时操作电脑上的 App。你可以边看边改主意，它也能跟着调整。这集从最简单的 PPT 改色开始，指南里也有开源工具 **Freefall** 的操作步骤。

<br clear="right">

[![第 01 集练习目标示意图，三根柱子由灰变蓝再变橘，数值始终是 2、4、6](guides/01-skydive/assets/color-test.svg)](guides/01-skydive/README.md)

**[打开图文指南 →](guides/01-skydive/README.md)**　·　[复制改色口令](guides/01-skydive/README.md#三句口令)　·　[练习数据](guides/01-skydive/coffee-breaks.tsv?raw=1)　·　[Python 检查](guides/01-skydive/README.md#用-python-核对图表)

本集 MV 是动画演绎。上图展示练习目标，两款工具的 PowerPoint 操作均待逐步实测。

## 你试到哪一步了？

欢迎在 [Issues](https://github.com/voylex/kevin-meow-ai-playbook/issues) 贴出系统、工具版本、指令和实际结果。用 Freefall 时也请写上模型和模式。请先移除工作内容、个人信息和密钥。
