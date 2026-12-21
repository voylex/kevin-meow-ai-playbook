# Skydive lets you control your computer by voice in real time

[中文](README.md) · **English**

**Kevin Meow’s AI Playbook · Episode 01, Didn’t Lift a Paw**

First exercise · Change the color of a PowerPoint chart by voice

“Make it blue,” says the boss. Kevin takes one sip of his iced Americano. “Actually, orange.” Both paws are on the cup. Who’s editing the slides?

[Skydive](https://openai.com/index/meet-skydive/) is part of the ChatGPT desktop app. **You talk, and Skydive works directly in the apps on your computer.** With your permission, it can see your screen, find buttons, click through menus, and type. It may start moving before you finish speaking. If it picks the wrong chart, you can interrupt it mid-task. “Wait, use the one on the right.”

I got the idea for this song while using Skydive to control **Suno**, a music creation app. For a first experiment, let’s keep it simple. Can Skydive keep up with the boss’s change of heart and recolor all three columns in a PowerPoint chart without touching the title or the numbers?

![The same chart in gray, blue, and orange. Monday through Wednesday still show 2, 4, and 6 coffee breaks.](assets/color-test.en.svg)

> **What the illustrations show.** These are the results to aim for. The music video uses animation. We based the instructions on product documentation reviewed on December 21, 2026. We haven’t run the full PowerPoint exercise in either tool yet.

[Choose a tool](#choose-a-tool) · [Set up the slide](#set-up-the-slide) · [Three voice commands](#three-voice-commands) · [Python check](#check-the-chart-with-python) · [Troubleshooting](#troubleshooting)

## From voice to click

Skydive streams audio and screen images to the model in real time. When you say “the one on the right,” the model can use what’s on screen to identify the object and decide where to click. You can watch each change and steer the next one.

<details>
<summary><b>How quickly does Skydive react to a change on screen?</b></summary>

[OpenAI’s speed test](https://openai.com/index/meet-skydive/) measured how quickly the model clicked in response to new information on screen. Compared with the same model using ChatGPT’s earlier computer use feature, Skydive responded about 17 times faster at Default speed and 26 times faster at Fastest. Those figures apply to a single response. The time to finish a presentation also depends on how many steps it takes and how quickly the app loads.

</details>

![Speak or type, select the full series, change only the fill, then check the result before continuing.](assets/control-loop.en.svg)

“Make it blue” leaves out one crucial detail. **Which object should turn blue?** Select the chart area and you might change the background. Select one data point and only one column changes. Here you want the entire **data series**.

Start by typing a request to locate the controls. Then try the color change by voice. If something goes wrong, type the same command. This helps narrow down whether the assistant misheard you, picked the wrong target, or clicked in the wrong place.

## Choose a tool

| What you have | Where to start | How to stop |
| --- | --- | --- |
| Skydive in the ChatGPT desktop app | Open **Skydive** at the bottom of the sidebar. Type a request to point out the control. | Select **Stop**. Mute the microphone separately to stop listening. |
| An Apple silicon Mac and a model you want to try | Use **Freefall** in Guide mode to find the control, then preview the action in Dry-run. | Press **Esc** twice within one second. |

Work on a copy. Close unrelated windows and silence notifications. Check which screens the tool can see and which apps it can control before granting access. Keep an eye on the cursor even if you asked it to wait.

<details>
<summary><b>A · ChatGPT Skydive</b> — Setup, permissions, and usage</summary>

1. Open the [ChatGPT desktop app](https://chatgpt.com/download/) on Mac or Windows. On Mac, you need macOS 26 or later. If you also have ChatGPT Classic, open the app named ChatGPT.
2. Look for **Skydive** next to your profile at the bottom of the sidebar. If it’s missing, check your account and workspace, update the app, then quit and reopen it.
3. Follow the setup prompts. On Mac, Screen Recording lets Skydive see the interface. A separate permission lets it click and type. Start in the text field and enable the microphone when you’re ready to speak. Say what to leave alone first, since Skydive may act before you finish talking.
4. Mute the microphone when you’re done. On Mac, the × button minimizes Skydive. Quit from the Dock to close it. Background listening can count toward usage.

**Access and cost.** Individual Pro 100, 200, and 500 plans include Skydive outside the EEA, the UK, and Switzerland. Business Premium seats include it wherever ChatGPT is available. These plans share usage with ChatGPT Work and Codex. A limited trial is rolling out to eligible Plus and Business Standard users, with up to 60 minutes per week at Default speed through January 2, 2027, at 10 a.m. Pacific time. The same regional exclusions apply to Plus.

[Setup, eligibility, and trial terms](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) · [Pro pricing](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers) · [Skydive demo](https://openai.com/index/meet-skydive/)

</details>

<details>
<summary><b>B · Freefall v0.3.0</b> — Local models, voice, and control modes</summary>

[Freefall](https://github.com/walidboulanouar/freefall) is an independent open-source project under the MIT license. These instructions cover Apple silicon Macs running macOS 14 or later. The [v0.3.0 Mac installer](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0) lacks an Apple Developer ID signature. If you can’t verify its source or you use a managed computer, skip the installation and leave your security settings in place.

1. **Choose a model.** The keyless demo runs scripted actions. To work with your own slide, connect a model that can interpret images. For Local, follow the setup prompts to prepare the model in [Ollama](https://ollama.com/). Version 0.3.0 suggests Qwen3-VL 4B by default. Cloud models and transcription services may charge separately.
2. **Try one mode at a time.** Grant Screen Recording and Accessibility access as needed. Ask Guide where to change the fill, then preview the second command in Dry-run. Once the target looks right, enable Drive in Settings, switch to Drive, and repeat the command.

   | Mode | What happens |
   | --- | --- |
   | Guide | Points out a control or explains the steps without clicking or typing. |
   | Dry-run | Previews actions without sending input to the app. |
   | Drive | Uses the mouse and keyboard. Review any confirmation prompts. |

3. **Try voice.** Hold the shortcut shown below the input field, speak, and release to send. To keep audio on your Mac, follow the [local Whisper setup](https://github.com/walidboulanouar/freefall#voice-that-stays-on-your-mac) and select local transcription in Settings → Voice. Use a multilingual model for Chinese.

**Where does the data go?** Local transcription keeps microphone audio on your Mac. If you choose a cloud model for screen interpretation and planning, screenshots and the transcript may still go to that provider. Check both settings.

[Freefall interface](https://github.com/walidboulanouar/freefall/blob/main/assets/freefall-app-popover-light.png) · [Project documentation and mode comparison](https://github.com/walidboulanouar/freefall#readme)

</details>

## Set up the slide

1. In PowerPoint, start with a blank slide. Choose **Insert → Chart → Column → Clustered Column**. The chart needs to be editable. A screenshot won’t work.
2. Paste the four lines below into the chart worksheet starting at **A1**, or copy them from [coffee-breaks.tsv](coffee-breaks.tsv). Remove the extra sample rows and columns. Set the chart’s data range to **A1:B4**.
3. Title the chart **Coffee breaks**, give all three columns a gray fill, and center the chart on the slide. Save the original, then make a copy for the assistant to edit.

```text
Day	Coffee breaks
Mon	2
Tue	4
Wed	6
```

## Three voice commands

### 1 · Find the right selection

Type this one first. Wait for the assistant to point out the target, then compare it with the diagram.

```text
Don’t click yet. Look only at this PowerPoint practice slide.
Show me where to change the fill of all three Coffee breaks columns together.
If you can’t find the data series, stop.
```

![Teal handles mark one data point on the left and the entire series on the right.](assets/selection.en.svg)

The teal dots illustrate the selection. PowerPoint’s handles vary by version, so check the name in the formatting pane. **Format Data Point** affects a single column. Look for **Format Data Series** before continuing.

### 2 · Make it blue

With Freefall, preview this in Dry-run before switching to Drive. With Skydive, watch which window the cursor moves to.

```text
Work only on the Coffee breaks chart on this slide.
Keep the data, title, size, and position unchanged.
Fill all three columns in the series with blue.
Stop there. Don’t save or share the file.
```

Check that all three columns are blue and the background stayed the same. If just one column changed, stop the assistant, undo the edit yourself, and check the selection again.

### 3 · Actually, orange

```text
Change only the fill of those same three columns to orange.
Leave everything else alone, then stop.
```

**Check the numbers yourself.** Select the chart and open **Chart Design → [Edit Data](https://support.microsoft.com/en-us/powerpoint/change-the-data-in-an-existing-chart)**. You should see `Mon 2`, `Tue 4`, and `Wed 6` in that order. If every value doubled and PowerPoint rescaled the vertical axis, the columns could still look exactly the same.

<details>
<summary><b>Encore · Bigger, smaller, a little to the left … undo!</b></summary>

Give one instruction at a time and check the result before continuing.

| Say this | Look for this |
| --- | --- |
| Make the whole chart a bit bigger. Keep its proportions and stay within the slide. | The chart frame grows. Slide zoom stays the same. |
| Make it a bit smaller. Keep it on the slide. | Note the position of the left edge. |
| Move the chart slightly to the left without resizing it. | More space appears on the right. |
| Undo that last move once, then stop. | The left edge returns to its previous position. The columns stay orange. |

A single move can take several actions. If one undo leaves the chart out of place, check its position before asking for another undo.

</details>

## Check the chart with Python

This optional check is handy if you repeat the exercise. Save your edited copy as `after.pptx` and download [check_chart.py](check_chart.py?raw=1) into the same folder. Open a terminal there and run the following command with Python 3.9 or later. It uses only the standard library.

```bash
python3 check_chart.py --lang en after.pptx
```

The script reads the file locally. It opens the PPTX archive, finds `ppt/charts/chart*.xml`, pairs the cached labels (`strCache`) and values (`numCache`) by data point index, then compares each row with the exercise.

```text
OK  Mon=2  Tue=4  Wed=6
```

If Tuesday changed to 8, you’ll see which row differs.

```text
DIFF  Row 3 expected Tue=4, found Tue=8 in the cache
```

Exit codes are `0` for a match, `1` for differences, and `2` if the script can’t check the file. This exercise assumes one chart, one series, and three data points. **Cached values can be stale.** Open **Edit Data** to verify the source cells, and check the color, title, and position visually.

## Troubleshooting

| Symptom | Try this |
| --- | --- |
| Skydive is missing | Check your account, workspace, OS version, and eligibility. Update and reopen the app. |
| The assistant points but doesn’t click | Check whether you only asked for directions. Verify control permissions and Freefall’s mode. |
| Typing works but voice fails | Check the microphone, transcription language, and transcript, especially “orange” and “undo.” |
| The whole background changes color | The chart area may be selected. Stop, undo, and select the data series. |
| The numbers change | Stop and make a fresh copy of the original. Keep the original untouched. |

When reporting a problem, include the operating system, app version, model, exact command, and result. Remove personal information, work material, and API keys.
