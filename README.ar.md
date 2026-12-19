[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

<div dir="rtl">

# محرك تجميع الفيديو ثلاثي المراحل عبر FFmpeg و TTS

</div>

[![CI](https://github.com/mrhusiling/ffmpeg-tts-video-assembler/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/ffmpeg-tts-video-assembler/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/Interactive_Portfolio-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

<div dir="rtl">

> **خط إنتاج آلي للفيديو: المرحلة 1 تبني الخط الزمني وملف `.srt`، والمرحلة 2 تولد شرائح الفصول وحركة Ken Burns، والمرحلة 3 تمزج 3 طبقات صوتية في ملف MP4 مع صور فحص الجودة و Excel.**

---

## عرض التنفيذ الحي ومعاينة النتائج

</div>

![Live Execution Demo](assets/demo.gif)

<div dir="rtl">

### قبل المعالجة ← بعد المعالجة (مخرجات معتمدة)

</div>

![Before and After Preview](assets/preview.png)

<div dir="rtl">

> **ملاحظة الخصوصية (NDA):** تم إخفاء جميع أسماء الشركات والنطاقات والمعرفات التجريبية بالرمز `**`، ولا يحتوي المستودع على أي مفاتيح API أو روابط خاصة.

---

## لمن هذا الحل وما المشكلات التي يعالجها؟

| الفئة المستهدفة | المشكلة اليدوية | النتيجة المؤتمتة |
| :--- | :--- | :--- |
| **صنّاع المحتوى التدريبي والشروحات** | مزامنة التعليق الصوتي والترجمة والبطاقات يدوياً يستغرق ساعات طويلة | حساب دقيق للأزمنة وتوليد `subtitles.srt` و `timeline.json` تلقائياً |
| **فرق أتمتة الوسائط** | تداخل صوت الخلفية مع التعليق وضعف تزامن المؤثرات الصوتية | مزج 3 طبقات عبر مرشحات FFmpeg `adelay` و `amix` مع إخراج `+faststart` |
| **مراجعو الجودة** | صعوبة فحص العشرات من الفيديوهات المنتجة بصرياً | استخراج تلقائي لصورة فحص الجودة `qc_frame_01.jpg` وجدول `.xlsx` |

---

## المزايا ومخطط سير العمل

</div>

```mermaid
flowchart LR
    A["Chapter Script + Pluggable TTS"] --> B["Stage 1: Exact timeline.json + subtitles.srt"]
    B --> C["Stage 2: Chapter Cards + Ken Burns zoompan MP4"]
    C --> D["Stage 3: 3-Layer Audio amix (Voice + BGM + SFX)"]
    D --> E["+faststart MP4 + QC Frame + .xlsx Timeline"]
```

<div dir="rtl">

- **لا يتطلب تثبيتاً يدوياً لـ FFmpeg:** يعتمد على `imageio-ffmpeg` للعمل بسلاسة على كل الأنظمة.
- **حركة Ken Burns الاحترافية:** تحريك ناعم للشرائح مع بطاقات فصول واضحة.
- **مزج صوتي ثلاثي الطبقات:** دمج التعليق مع موسيقى خلفية منخفضة ومؤثرات مؤقتة.
- **حزمة تسليم متكاملة:** ملف `.mp4` و `.srt` وصورة QC وملف Excel زمني.

---

## مقتطف من الكود الأساسي

</div>

```python
fc_parts = ["[0:a]volume=0.08[bgm]", "[1:a]adelay=0|0,volume=0.20[sfx0]"]
for ch in timeline["chapters"]:
    delay_ms = int(round(ch["voice_start"] * 1000))
    fc_parts.append(f"[{in_idx}:a]adelay={delay_ms}|{delay_ms},volume=1.0[v{ch['index']}]")
fc_parts.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=longest:normalize=0[aout]")
```

<div dir="rtl">

---

## التشغيل السريع والاختبارات الآلية

</div>

```bash
pip install -r requirements.txt
python video_assembler.py --output-dir out
python -m unittest discover -s tests -v
```

<div dir="rtl">

---

## هل ترغب في معاينة مجانية على بياناتك؟

أرسل 1–2 عينة عبر [mrhusiling.github.io](https://mrhusiling.github.io#estimator) أو البريد `mr.husiling@gmail.com` للحصول على **معاينة مجانية من 20 صفاً** قبل الطلب.

</div>
