[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# 三阶段模块化 FFmpeg + TTS 配音视频自动化合成引擎

[![CI](https://github.com/mrhusiling/ffmpeg-tts-video-assembler/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/ffmpeg-tts-video-assembler/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/在线作品集-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

> **工业级脚本化视频合成流：Stage 1 产出精确时间轴与 `.srt` 字幕，Stage 2 渲染章节卡片与 Ken Burns 运镜画面，Stage 3 实现三轨混音（人声 + BGM 闪避 + 定时音效）封装快启 MP4、QC 抽帧与 Excel 清单。**

---

## 执行过程演示与成品预览

![Live Execution Demo](assets/demo.gif)

### 处理前后对比（Before 原始输入 → After 成品交付）

![Before and After Preview](assets/preview.png)

> **隐私脱敏说明**：演示图、日志与测试样本中的实体名、邮箱、域名及单号均已按规范使用 `**` 脱敏处理，仓库仅保留通用核心技术实现，不含任何硬编码密钥或真实业务端点。

---

## 适用客户与解决的业务痛点

| 目标客户群体 | 人工痛点 | 自动化收益 |
| :--- | :--- | :--- |
| **教程与自媒体批量生产团队** | 剪辑软件里手动对齐配音、字幕、章节转场卡和背景音乐音量极耗时 | 程序化计算精确累计偏移量，自动同步生成 `timeline.json` 与 `.srt` 字幕 |
| **自动化视频流水线维护者** | 缺乏多轨混音规范，人声被背景音乐盖住或音效时机偏移 | 使用 FFmpeg `adelay` + `amix` 实现毫秒级三层混音与无损封装快启 MP4 |
| **交付质量审核人员** | 批量成片缺少快速抽检机制 | 自动抽帧产出 `qc_frame_01.jpg` 质检图与章节时长 `.xlsx` 台账 |

---

## 核心功能与处理流程

```mermaid
flowchart LR
    A["Chapter Script + Pluggable TTS"] --> B["Stage 1: Exact timeline.json + subtitles.srt"]
    B --> C["Stage 2: Chapter Cards + Ken Burns zoompan MP4"]
    C --> D["Stage 3: 3-Layer Audio amix (Voice + BGM + SFX)"]
    D --> E["+faststart MP4 + QC Frame + .xlsx Timeline"]
```

- **跨平台内置 FFmpeg**：依赖 `imageio-ffmpeg` 自动调用二进制，无需手动配置系统环境变量。
- **平滑 Ken Burns 运镜**：章节卡片自动拼接放大缓动画面，告别死板幻灯片。
- **毫秒级三轨混音**：`filter_complex` 精确控制主音轨、背景低音轨与转场音效延迟。
- **完整交付资产包**：一次运行产出成片 `.mp4`、`.srt`、QC 抽帧图及 Excel 清单。

---

## 核心代码片段

```python
fc_parts = ["[0:a]volume=0.08[bgm]", "[1:a]adelay=0|0,volume=0.20[sfx0]"]
for ch in timeline["chapters"]:
    delay_ms = int(round(ch["voice_start"] * 1000))
    fc_parts.append(f"[{in_idx}:a]adelay={delay_ms}|{delay_ms},volume=1.0[v{ch['index']}]")
fc_parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=longest:normalize=0[aout]")
```

---

## 快速运行与自动化测试

```bash
pip install -r requirements.txt
python video_assembler.py --output-dir out
# 运行单元测试：
python -m unittest discover -s tests -v
```

---

## 需要定制自动化脚本？

欢迎通过 [mrhusiling.github.io](https://mrhusiling.github.io#estimator) 或发送邮件至 `mr.husiling@gmail.com` 提交 1–2 份样例（可脱敏），下单前先为您提供 **20 行免费预览结果**。
