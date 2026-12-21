# Grok Bot：让 AI 帮你打电话

**中文** · [English](README.en.md)

**Kevin Meow’s AI Playbook · 第 02 集《我又没撞车》**　｜　入门示例：用英语打电话问车险

「打给这家，请稍等一下。打给那家，请明天再打。」Kevin 听了一下午的等待音乐，突然想起来，能不能让 Grok 替我打这通电话？

[Grok Bot](https://www.youtube.com/watch?v=V2OVD7K6KBo&t=223s) 有个很适合北美生活的功能。**你用中文交代任务，它可以拨出电话，用英语跟接电话的人交谈。** 比如问修车店周六能不能直接过去，问餐厅周末六个人要不要订位，或者问保险公司怎么办理报价。

跟平时开语音和 Grok 聊天有什么区别？平时是你跟 AI 说话。这次电话那头是店员，Grok 替你问。你还可以提前告诉它，遇到什么情况要追问，什么时候该停下来让你接手。

## 第一次试，先问修车店两个问题

打开 Grok Bot，先看账号有没有拨打外部电话的入口，核对可拨地区、号码限制、额度和费用。[查看订阅方案](https://grok.com/pricing) · [看外呼演示（3:43）](https://www.youtube.com/watch?v=V2OVD7K6KBo&t=223s) · [看通话控制（6:10）](https://www.youtube.com/watch?v=V2OVD7K6KBo&t=370s)

把下面这段贴进对话，先看它打算怎么问。换一家店时，改掉店名、号码和问题就行。

```text
先别拨号。请用中文复述任务，写出你准备说的英文开场白，等我明确确认。
我要你用英语打给 [修车店名]，号码是 [我已核实且对方允许 AI 来电的号码]。
开头说明你是替顾客来电的 AI 助手，问对方是否愿意继续。对方拒绝就结束。
问这周六能不能直接去换机油。如果必须预约，最早几点有空？
只问时间，不订位、不留个人信息。只打一次，没人接就停。
结束后用中文告诉我对方确认了什么、还有什么没问到、下一步我需要做什么。
```

**拨号前**，核对号码和任务范围，确认对方允许 AI 来电、已取得必要同意并了解录音安排。公开号码本身不代表同意。没把握或账号没有外呼入口，就让 Grok 模拟店员，自己照着英文打。[美国 FCC 关于人工语音电话的说明](https://docs.fcc.gov/public/attachments/FCC-24-17A1_Rcd.pdf)

**挂电话后**，看它有没有问到你真正关心的事。比如店员只说「周六九点开门」，你还不知道能不能直接去换机油。这时应该把「是否需要预约」留在待确认里。

## 本集示例 · Grok 在问价，我在喝茶

Kevin 的车险续保要半年 **$2,800**。这次把修车店换成保险公司，让 Grok 先问清楚能不能按原保障报价、有哪些折扣。需要核验身份和提交资料时，Kevin 自己接手。

> MV 是剧情演绎，金额为虚构示例。我们尚未用 Grok 实拨保险公司，也没有拿到真实报价。

### 1　先让 Grok 排练，别急着拨号

打开 Grok，复制下面这段。只做演练时用州名和虚构数字即可。把方括号换成自己的非敏感条件。

```text
先不要拨号，也不要提交表单。我要在[加州]比较下一期私人车险。
请扮演英文客服，一次只问我一个问题，用中文解释我没听懂的术语。
假设期限[6个月]，碰撞险自付额[$500]，综合险自付额[$250]。
先演练核对保障，再故意把其中一个自付额改高，看我能否发现。
结束后给我一份待问清单和三句可以照读的英文。不要索取身份信息。
```

### 2　如果对方接受 AI 来电，让 Grok 先问流程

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

### 3　本人接手，拿到能比较的数字

通过自己核实的官方渠道提供必要资料。跳过第 2 步也可以直接照读以下话术。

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

**拿到书面报价了？** [去附录看看，为什么便宜 $600 的报价，按原条件重算只差 $320。附比价表和本地检查脚本 →](compare.md)
