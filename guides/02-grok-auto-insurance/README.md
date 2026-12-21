# 我又没撞车，车险怎么贵了？用 Grok 问价，自己核对报价

**中文** · [English](README.en.md)　|　硅谷打工喵 Kevin · 第 02 集 · 美国个人车险 · 2026-12-21

Kevin 收到一张半年 **$2,800** 的续保单。另一家说只要 **$2,200**。罐头先别开，问一句 **“碰撞险自付额还是 $500 吗？”**

这份指南帮你准备一通英文询价电话，拿到可核对的书面报价。第一次只问一家。准备好续保通知、保单摘要页（Declarations Page）和 [空白比价表](quotes.tsv?raw=1)，用 Excel 或 Numbers 打开表格。

> **验证范围**　MV 为剧情演绎。下文金额均为虚构示例。已用示例验证比价脚本，尚未用 Grok 致电保险公司或取得真实报价。各州、公司、保单和折扣条件有差异。

## 先看懂这 600 美元

| 同一辆车，同一驾驶人 | 续保 | 报价 A | A 重新报价后 |
|---|---:|---:|---:|
| 6 个月含手续费总额 | $2,800 | $2,200 | $2,480 |
| 碰撞险自付额 Collision deductible | $500 | **$1,000** | $500 |
| 综合险自付额 Comprehensive deductible | $250 | $250 | $250 |
| 与续保的差额 | — | 低 $600，条件不同 | 低 $320，其他条件假设一致 |

第一次报价把碰撞险自付额提高了 $500。不能直接把这 $500 从 $600 里扣掉，自付额与符合条件的理赔有关，保费则是买保障的价格。请对方按原条件重报，再算价差。上表的 $2,480 是假设拿到的新报价。参见 [NAIC 车险选购手册](https://content.naic.org/sites/default/files/consumer-auto-shopping-tool.pdf)。

## 1　先抄这几项，原保单留在自己电脑上

从下一期续保通知抄总价，从保单摘要页抄保障。核对新旧生效日，确保比较的是同一段时间。不要把整份保单上传给聊天工具。

| 看到的英文 | 填什么 |
|---|---|
| Policy term / total premium | 起止日、整期保费、分期费用、首付是否已计入。按同一种付款方式比较，别拿首付当月供 |
| Bodily injury / property damage liability | 人身伤害每人、每事故限额及财产损失限额。照原单抄，别把合并限额拆成三个数 |
| Collision / comprehensive | 分别抄两个自付额。没有某项写“无”，别填成 $0 自付额 |
| UM/UIM、MedPay、PIP | 按原单抄无保险或保额不足驾驶人保障、医疗支付和人身伤害保护的适用项、限额及自付额 |
| Other coverages / exclusions | 租车补偿每天和总限额、道路救援、附加条款、除外责任、排除驾驶人 |
| Rating assumptions | 车辆、驾驶人、常停地点、用途、真实年里程、付款方式一致。表中只记是否已核对，身份信息留在本地 |

表里的数字只为演示比较方法，不代表推荐配置。[加州保险局的比较工具](https://interactive.web.insurance.ca.gov/apex/f?p=111:10)可用来了解当地示例，个人报价仍要向保险公司确认。

## 2　先让 Grok 排练，别急着拨号

打开 Grok，复制下面这段。只做演练时用州名和虚构数字即可。把方括号换成自己的非敏感条件。

```text
先不要拨号，也不要提交表单。我要在[加州]比较下一期私人车险。
请扮演英文客服，一次只问我一个问题，用中文解释我没听懂的术语。
假设期限[6个月]，碰撞险自付额[$500]，综合险自付额[$250]。
先演练核对保障，再故意把其中一个自付额改高，看我能否发现。
结束后给我一份待问清单和三句可以照读的英文。不要索取身份信息。
```

**能否代拨？** [Grok Bot 外呼演示（3:43 起）](https://www.youtube.com/watch?v=V2OVD7K6KBo&t=223s)展示了电话功能。[订阅页](https://grok.com/pricing)核对时列出 Premium 每月 30 美元含 Grok Bot。外呼权限、额度、号码限制和额外费用要在自己账号确认。先在 Grok Bot 对话里问“你能否拨打美国保险公司公开业务电话？只说明权限和费用，先别拨号”。核对界面实际可用的工具和确认提示，单凭文字回复不能证明可以拨号。没有入口或对费用没把握，直接用第 4 步。

## 3　如果对方接受 AI 来电，让 Grok 先问流程

从保险公司官网核对报价专线。只在已确认对方允许 AI 联系、所需同意已取得时使用。美国部分人工语音电话受到事先同意要求约束，公开号码本身不等于同意。无法确定、号码是个人手机、或无法确认录音安排时，改为本人致电，不录音。[FCC 人工语音电话说明](https://docs.fcc.gov/public/attachments/FCC-24-17A1_Rcd.pdf)

在 Grok Bot 新对话填好下方内容。先检查它复述的号码、身份说明和停止条件，确认无误再单独授权这一次电话。

```text
目标：向[公司]的[已核实且允许 AI 来电的业务号码]用英文咨询[州]个人车险。
先列出计划和目标号码，等待我确认。仅限一次电话，不自动重拨或改拨其他号码。
开头说明你是代表一位消费者的 AI 助手，询问对方是否愿意继续。拒绝就结束。

请问当地是否接受新客户、能否按现保单相同保障和自付额出书面报价、
需要哪些资料、本人如何通过官网安全提交。再问低里程、安全驾驶、租客险组合
的资格、所需证明、是否需要安装行车监测 App，以及优惠何时失效。
没有准确资料就不要猜，不要要求对方凭空估价。
只问一般流程，不冒充本人，不调取我的账号、文件、邮件或个人资料。
如需身份核验、本人同意、驾照、VIN、付款或其他个人信息，询问本人接手方式后结束。
不授权查档、投保、改保、取消、预约回电、营销订阅或交易。
结束后用中文分列：对方确认事项、未知事项、本人下一步。
未接通、语音信箱或只拿到估算都明确标记，绝不编造报价或节省金额。
```

**English prompt for Grok Bot**

```text
Show me your plan and the verified business number [number] for [insurer] in [state].
Wait for my explicit approval. Make one call only. Identify yourself as an AI
assistant for a consumer and ask if the representative is willing to continue.
If declined, stop. Ask whether they accept new auto customers, how to get a written
like-for-like quote, and how I can submit documents securely myself. Ask about
low-mileage, safe-driver and renters bundle eligibility, monitoring and expiration.
Do not access my accounts or disclose personal data. If verification or consent
is needed, ask how I can take over and end the call. No applications, reports,
purchases, changes, cancellations, callbacks or redials. Separate confirmed facts,
unknowns and next steps. Never invent a quote or treat an estimate as a firm offer.
```

## 4　本人接手，拿到能比较的数字

通过自己核实的官方渠道提供必要资料。跳过第 3 步也可以直接照读以下话术。

**要求同条件报价**

> Hi, I’m shopping for auto insurance. Could you match the coverages, limits and deductibles on my current declarations page and send me an itemized written quote? I’m only requesting a quote today.

**听到月付很低，追问总额**

> What’s the total for the full six-month term, including the down payment and all installment fees? Is anything still subject to verification?

**对方改了自付额**

> Could you rerun that with a $500 collision deductible and a $250 comprehensive deductible, keeping everything else the same?

把示例里的期限和两个数字换成原保单的值。再挑需要的问：

- **少开车**　Does my current annual mileage qualify for a discount? What proof do you need?
- **安全驾驶**　Does this require a tracking app? Could my rate go up based on the driving data?
- **租客险组合**　Could you show me auto alone and the combined cost of auto and renters insurance separately?
- **优惠期限**　Which discounts are introductory? When does this quote expire?

组合价要把两份保单换算到同一期间再相加。拿到书面文件后本人检查，尤其留意核保条件、优惠期限、除外责任和生效时间。报价本身不代表保障已生效。

## 5　把书面报价放在一起核对

打开 [空白表](quotes.tsv?raw=1)，每家填一行。首行数据填续保条件，后面填新报价。未知项留空，确认没有的保障填“无”。同一项用同一种写法。总额栏填已含所有必付费用的美元数字，不加货币符号或逗号，费用栏仅作备忘。折扣资格、除外责任及投保条件核对完后，最后一列才填 YES。

[示例表](example.tsv) 可直接查看。也可以把 [检查脚本](check_quotes.py?raw=1) 和两张表放在同一个目录，用 Python 3 在本机运行。脚本不联网，按填入的文本做初筛。

```bash
python3 check_quotes.py example.tsv
python3 check_quotes.py quotes.tsv
```

示例 A 应指出碰撞险自付额不同，A-revised 才显示同条件价差 $320。若出现空格、期限不同、付款条件不同或核验未完成，先补资料。脚本无法发现你没有抄进表里的条款。即使显示价差，最终仍要本人确认书面条款。

**卡住了？** 机器人菜单绕圈就停止，改用官网报价入口。只给口头月付就先记“待确认”。对方只肯给组合价就请其分列两份保单，无法拆开时单独比较组合总价。没有便宜的也可以收工，至少知道这次续保贵在哪里。

想请 AI 再看一眼，可以只粘贴去标识的表格，并附这条指令：

```text
以第一行续保为基准。逐项列出期限、保额、两个自付额、附加保障、除外责任、
付款方式和折扣条件的差异。缺失就写未知，不得自行补全。只有同条件且已核实的
书面报价才能计算整期价差。每个不可比项给一句英文追问，不替我作投保决定。
```
