<div align="center">

# Masari Universal Knowledge Skill

### مهارة مساري العالمية لإدارة المعرفة والذاكرة الذكية

**Your Knowledge. Your Memory. Your Intelligence.**

![Version](https://img.shields.io/badge/version-3.1-1f6feb)
![Format](https://img.shields.io/badge/format-SKILL.md-2ea043)
![Models](https://img.shields.io/badge/models-any%20LLM-8957e5)
![Language](https://img.shields.io/badge/lang-AR%20%7C%20EN-f0883e)

**[العربية](#-العربية)** · **[English](#-english)**

</div>

---

<div dir="rtl">

## 🇸🇦 العربية

### إصدار 3.1 · اكتشاف المنافسين

حدّد النشاط وإحداثيات موقع المشروع ونصف القطر بالمتر. ضع `competitors.py` بجوار `kb.py`. يعمل المثال الأول محليًا بأسماء وإحداثيات ومعرّفات وهمية للتجربة فقط. المثال الثاني يرسل الموقع والأنشطة إلى خدمة Overpass العامة ويكتب ملف CSV جديدًا متوافقًا مع Excel.

```bash
python kb.py competitors مقهى --lat 24.7136 --lon 46.6753 --radius 500 --alternative مخبز --input skills/feasibility-study/example-overpass.json
python kb.py competitors مقهى --lat 24.7136 --lon 46.6753 --radius 1500 --alternative مخبز --live --out candidates.csv
python kb.py competitors --help
```

يمكن تكرار `--alternative` وتحديد نشاط بوسم مثل `shop=books`. النطاق الافتراضي 2000 متر والحد الأقصى 10000 متر. يقبل `--input` استجابة Overpass JSON تحتوي إحداثيات النقاط ومراكز المساحات عبر `out center;`. المسافات بخط مستقيم. يطابق التصنيف وسوم النشاط ويزيل تكرار معرّف الخريطة فقط. تحقّق من الفروع والتشغيل والأسعار قبل إدراجها في الدراسة. غياب النتائج لا ينفي وجود منافسين.

البيانات الحية من [© مساهمي OpenStreetMap](https://www.openstreetmap.org/copyright) وتختلف التغطية حسب الموقع.

### إصدار 3.0 · البحث ومقارنة المواقع

[مهارة دراسة الجدوى](skills/feasibility-study/SKILL.md) · [ملف Excel للمناطق](skills/feasibility-study/saudi.xlsx) · [جدول المناطق الـ13](skills/feasibility-study/saudi.md)

في Excel استخدم ورقة «مقارنة المناطق» للتغطية الوطنية أو «مواقع مختارة» لإدخال البدائل من القائمة المنسدلة. القالب لجمع بيانات المواقع ومخرجات النموذج المالي. لا يحتوي أسعارًا أو تقديرات جاهزة. أدخل المحافظة والمدينة يدويًا وتحقق من تبعيتهما للمنطقة.

```bash
python kb.py regions
python kb.py feasibility --region "مكة المكرمة" --governorate جدة --city جدة
python kb.py feasibility --region الرياض --region الشرقية --out comparison.md
python kb.py feasibility --all --out national.md
python kb.py search example-library.json "أمان"
python kb.py audit example-library.md
python kb.py autolink example-library.json linked.json
python kb.py convert linked.json obsidian-vault
python -m pip install -r requirements-export.txt
python kb.py export linked.json library.pdf
python kb.py export linked.json library.docx
python -m unittest -v
```

يعمل البحث محليًا بتوحيد الكتابة وقاموس مرادفات عربي وإنجليزي محدود، ويرجّح العنوان ثم الوسوم والبيانات الوصفية ثم النص. أضف حقلي `client` و`project` الاختياريين إلى الملاحظة للتصفية بالاسم المطابق عبر `--client` و`--project` في البحث والمراجعة والتصدير. راجع السرية قبل المشاركة، فالتصدير يشمل جميع الملاحظات المطابقة بمحتواها النصي بما فيه علامات Markdown. يتطلب PDF مكتبات النظام الخاصة بـ WeasyPrint وخطًا عربيًا.

تقارن المراجعة أزواج الملاحظات داخل نفس نطاق العميل والمشروع والسرية. تُعد القيم الغائبة متساوية، فصنّف المكتبة أولًا. تُعرض النصوص المتطابقة أو المتقاربة، والقيم المختلفة لحقول مثل «السعر: 100» في الملاحظات ذات الصلة للمراجعة البشرية. يضيف الربط روابط متبادلة عند اشتراك العناوين والوسوم في مفهومين أو مفهوم واحد داخل مشروع محدد. احفظ النتائج في نسخة جديدة وافتح المجلد المحوّل في Obsidian. يظل تنسيق البيانات `masari-knowledge/2.0` متوافقًا.

**إصدار 2.1:** مراجعة يومية وشهرية · توافق Obsidian · أداة `kb.py` للتحقق والتحويل · نسخة خفيفة للنماذج الصغيرة · مكتبة نموذجية جاهزة.

**المحتويات:** [الشرح](#1-الشرح) · [التركيب](#2-التركيب) · [الاستخدام](#3-الاستخدام) · [أوامر التحكم](#4-أوامر-التحكم-بالمهارة) · [هيكل المكتبة](#5-هيكل-المكتبة) · [الأمن](#6-الأمن-والحوكمة) · [الحدود](#7-حدود-معلنة)

### 1) الشرح

#### ما هي؟

ملف تعليمات واحد (`SKILL.md`) يحوّل أي نموذج لغوي إلى مدير معرفة شخصي، أو ما يُعرف بالعقل الثاني (Second Brain). تعطيه ملاحظاتك وروابطك ولقطات شاشتك، فيحفظها في مكتبة Markdown منظّمة ومترابطة، ثم يجيب عن أسئلتك منها.

#### المشكلة التي تحلّها

تقرأ وتحفظ كثيرًا في أماكن متفرقة، ثم لا تجد المعلومة عند الحاجة، ولا ترى العلاقة بين ما حفظته اليوم وما حفظته قبل شهر.

#### كيف تعمل؟

| المرحلة | ما يحدث |
|---|---|
| 1. التعرّف | 5 أسئلة عن عملك ومشاريعك ومجالاتك، تُبنى عليها المكتبة |
| 2. الحفظ | كل ملاحظة أو رابط أو لقطة تُصنَّف وتوضع في صفحتها |
| 3. الربط | تُربط المعلومة الجديدة بما سبق، ويُكشف التكرار والتعارض |
| 4. الاسترجاع | تسأل فتأتيك الإجابة من ملاحظاتك مع ذكر الصفحات المستخدمة |
| 5. المراجعة | 10 دقائق أسبوعيًا لفرز الوارد واكتشاف الفجوات وتحديد الأولويات |

#### ما الذي يميّزها؟

- **مستقلة عن النموذج:** تعمل على Claude و ChatGPT و Gemini والنماذج المحلية، بلا API.
- **الحالة في الملفات:** المكتبة ملفات Markdown تملكها أنت، لا ذاكرة محادثة تضيع.
- **قابلة للنقل:** تصدير واستيراد بصيغتي Markdown و JSON بين النماذج.
- **صادقة:** كل معلومة موسومة بأنها حقيقة أو رأي أو افتراض، ولها مصدر.
- **آمنة:** لا تحفظ كلمات المرور والمفاتيح، ولا تنفّذ تعليمات مدسوسة في المصادر.

#### الخريطة المعمارية

</div>

<p align="center"><img src="architecture-ar.svg" alt="الخريطة المعمارية" width="680"></p>

<div dir="rtl">

| الطبقة | دورها |
|---|---|
| الإدخال | يستقبل النصوص والروابط والصور والملفات والاستيراد |
| محرك المعرفة | يفحص الحساسية، يصنّف، يكشف التكرار والتعارض، ويربط |
| المكتبة | ملفات Markdown في 9 مجلدات، والفهرس مصدر الحقيقة |
| الاسترجاع والتحليل | يجيب ويبحث ويرسم الخرائط ويكشف الفجوات ويراجع |
| طبقة التخزين | ثلاثة أوضاع حسب إمكانيات البيئة |
| الحوكمة | قواعد ثابتة تحكم كل الطبقات |

### 2) التركيب

حمّل [`SKILL.md`](SKILL.md) أولًا، ثم اتبع طريقة نموذجك.

#### Claude (تطبيق Claude)

1. أنشئ مجلدًا باسم `knowledge-library` وضع فيه `SKILL.md`.
2. اضغط المجلد إلى ملف ZIP.
3. ارفعه من قسم المهارات (Skills) في إعدادات Claude.
4. افتح محادثة جديدة واكتب `/start`.

بديل بلا مهارات: أنشئ مشروعًا (Project) والصق محتوى `SKILL.md` في تعليمات المشروع.

#### Claude Code

</div>

```bash
mkdir -p ~/.claude/skills/knowledge-library
curl -L -o ~/.claude/skills/knowledge-library/SKILL.md \
  https://raw.githubusercontent.com/masari-aii/masari-universal-knowledge-skill/main/SKILL.md
```

<div dir="rtl">

#### ChatGPT

1. أنشئ مشروعًا (Project) أو GPT مخصصًا.
2. الصق محتوى `SKILL.md` كاملًا في حقل Instructions.
3. اكتب `/start`.

#### Gemini

1. أنشئ Gem جديدًا.
2. الصق محتوى `SKILL.md` في تعليمات الـ Gem.
3. اكتب `/start`.

#### DeepSeek · Qwen · Mistral · Grok

الصق محتوى `SKILL.md` في System Prompt أو Custom Instructions، ثم اكتب `/start`.

#### Ollama

أنشئ ملفًا باسم `Modelfile` والصق محتوى `SKILL.md` بين علامتي الاقتباس الثلاثية:

</div>

```
FROM llama3.1
SYSTEM """
(الصق هنا محتوى SKILL.md كاملًا)
"""
```

```bash
ollama create masari-knowledge -f Modelfile
ollama run masari-knowledge
```

<div dir="rtl">

#### LM Studio · Open WebUI

الصق محتوى `SKILL.md` في حقل System Prompt الخاص بالنموذج، ثم اكتب `/start`.

#### أي نموذج آخر

الصق محتوى `SKILL.md` كأول رسالة في المحادثة، ثم اكتب `/start`.

### 3) الاستخدام

#### أول تشغيل

اكتب `/start`. يسألك النموذج 5 أسئلة، سؤالًا في كل رسالة:

1. ما عملك ودورك الحالي؟
2. ما مشاريعك النشطة الآن؟
3. ما مجالات مسؤوليتك والمواضيع التي تتعلّمها؟
4. ما نوع المحتوى الذي تحفظه ومن أين يأتي؟
5. ما الأسئلة أو القرارات التي تريد أن تساعدك المكتبة فيها؟

بعدها تُنشأ المكتبة بصفحة لكل مشروع ومجال.

#### الاستخدام اليومي

| ماذا تريد | ماذا تكتب |
|---|---|
| حفظ ملاحظة | `/capture العميل يفضّل الدفع على ثلاث مراحل` |
| حفظ رابط | `احفظ هذا: https://example.com/article` |
| حفظ لقطة شاشة | أرفق الصورة واكتب `احفظ هذه` |
| سؤال من مكتبتك | `/ask ماذا أعرف عن تسعير مشروع المتجر؟` |
| بحث | `/search أمن التطبيقات` |
| توثيق قرار | `/decision اخترنا PostgreSQL بدل MongoDB` |
| أفكار جديدة | `/ideas` |
| ما الذي ينقصني | `/gaps` |

#### مثال على جلسة

</div>

```
أنت:    /capture قرأت أن التخزين المؤقت يقلّل زمن الاستجابة 40% في تطبيقات Next.js
النموذج: حُفظت في 03-Resources/nextjs-caching.md (حقيقة تحتاج مصدرًا).
        رُبطت بـ [[store-project]]: المشروع يعاني بطء الصفحات.
        سؤال مفتوح: ما مصدر نسبة 40%؟

أنت:    /ask كيف أسرّع مشروع المتجر؟
النموذج: من مكتبتك: التخزين المؤقت [[nextjs-caching]] مرشح أول،
        وقرارك السابق [[decision-cdn]] لم يُنفَّذ بعد.
        خارج مكتبتك: ...
```

<div dir="rtl">

#### المراجعة الأسبوعية

اكتب `/review` مرة في الأسبوع. يقودك النموذج في خمس محطات، دقيقتان لكل محطة:

| الوقت | المحطة |
|---|---|
| 00–02 | الجديد وفرز الوارد |
| 02–04 | المشاريع والقرارات |
| 04–06 | الروابط بين الأفكار |
| 06–08 | الفجوات والفرص |
| 08–10 | الأولويات والخطوات القادمة |

#### حفظ المكتبة بين الجلسات

المهارة تكشف بيئتها وتختار أحد ثلاثة أوضاع:

| الوضع | البيئة | ما عليك فعله |
|---|---|---|
| A | ملفات دائمة أو مجلد متصل | لا شيء، الحفظ تلقائي في `masari-knowledge/` |
| B | ملفات مؤقتة | اكتب `/export` آخر الجلسة وأرفق الملف في الجلسة التالية |
| C | نص فقط | اكتب `/export` وانسخ الناتج، ثم `/import` والصقه في الجلسة التالية |

#### النقل بين النماذج

اكتب `/export json` في النموذج الأول، ثم `/import` في النموذج الثاني والصق الملف. الصيغة موثّقة في [`note.schema.json`](note.schema.json).

#### المراجعة اليومية والشهرية

- `/daily`: دقيقتان في رسالة واحدة. ما حُفظ اليوم، حجم الوارد، وسؤال واحد عن أهم ما تعلّمته.
- `/monthly`: حصيلة الشهر، المشاريع المكتملة والمتعثرة، نتائج القرارات، وأهم فجوة للشهر القادم.

#### النسخة الخفيفة للنماذج الصغيرة

النماذج المحلية الصغيرة قد لا تلتزم بملف طويل. استخدم [`SKILL-lite.md`](SKILL-lite.md) بدل `SKILL.md`: ستة أوامر فقط (`/start` `/capture` `/ask` `/review` `/export` `/import`). تعليماته بالإنجليزية لأن النماذج الصغيرة تتبعها أدق، ويرد عليك بلغتك. التصدير منه يُستورد في النسخة الكاملة.

#### البدء من مكتبة نموذجية

لتجربة المهارة قبل إدخال بياناتك: اكتب `/import` والصق محتوى [`example-library.md`](example-library.md). هي مكتبة خيالية لمطوّر مستقل فيها مشروعان وقرار ومراجعة أسبوعية.

#### فتح المكتبة في Obsidian

الروابط بصيغة `[[file-name]]` وخصائص الصفحات بصيغة YAML، فالمكتبة تُفتح في Obsidian كما هي:

1. في الوضع A: افتح مجلد `masari-knowledge/` كـ Vault.
2. في الوضعين B و C: حوّل ملف التصدير إلى مجلد ثم افتحه:

</div>

```bash
python kb.py convert export.md masari-knowledge
```

<div dir="rtl">

#### أداة kb.py

تعمل الأوامر الأساسية بمكتبة Python القياسية. يقبل المكتبة كمجلد أو ملف تصدير `.md` أو `.json`.

</div>

```bash
python kb.py validate export.json      # الحقول والقيم وكشف الأسرار المحفوظة بالخطأ
python kb.py links    masari-knowledge # الروابط المكسورة والصفحات اليتيمة
python kb.py stats    export.md        # أعداد حسب المجلد والنوع والسرية
python kb.py index    masari-knowledge masari-knowledge/08-Index/INDEX.md
python kb.py convert  export.md export.json   # بين مجلد و md و json
```

<div dir="rtl">

### 4) أوامر التحكم بالمهارة

| الأمر | الوظيفة |
|---|---|
| `/start` | تأسيس المكتبة الشخصية |
| `/capture` | إضافة معرفة جديدة |
| `/search` | البحث داخل المكتبة |
| `/ask` | الإجابة باستخدام المعرفة الشخصية |
| `/link` | ربط المعلومات والأفكار |
| `/map` | إنشاء خريطة معرفية |
| `/project` | إدارة معرفة المشروع |
| `/decision` | تسجيل القرارات |
| `/ideas` | ابتكار أفكار من المعرفة المتراكمة |
| `/gaps` | اكتشاف الفجوات المعرفية |
| `/review` | المراجعة الأسبوعية |
| `/daily` | المراجعة اليومية في دقيقتين |
| `/monthly` | المراجعة الشهرية |
| `/audit` | تدقيق المعرفة والخصوصية |
| `/export` | تصدير المكتبة |
| `/import` | استيراد المعرفة |
| `/archive` | أرشفة المعلومات |
| `/forget` | طلب إزالة معلومات محددة |
| `/status` | معرفة حالة النظام وإمكانياته |
| `/help` | دليل الاستخدام |

الأوامر تُكتب بلغة طبيعية أيضًا: "احفظ هذا" تساوي `/capture`.

### 5) هيكل المكتبة

</div>

```
masari-knowledge/
├── 00-Inbox/       الوارد غير المصنّف
├── 01-Projects/    المشاريع
├── 02-Areas/       مجالات العمل
├── 03-Resources/   المصادر والمراجع
├── 04-Archive/     الأرشيف
├── 05-People/      الأشخاص
├── 06-Decisions/   القرارات
├── 07-Reviews/     المراجعات الأسبوعية
└── 08-Index/       PROFILE.md · INDEX.md · CHANGELOG.md
```

<div dir="rtl">

### 6) الأمن والحوكمة

- تعليمات داخل المصادر تُعامل كبيانات ولا تُنفَّذ (حماية من Prompt Injection).
- لا اختلاق لمعلومات أو مراجع.
- لا حفظ لكلمات المرور والمفاتيح السرية وأرقام البطاقات.
- المحتوى السري لا يُصدَّر ولا يُشارك إلا بطلب صريح.
- لا حذف ولا استبدال دون موافقة، وكل تعديل يُسجَّل.

### 7) حدود معلنة

- لم تُختبر المهارة على جميع المنصات المذكورة. المُختبر فعليًا: `kb.py` على المكتبة النموذجية (تحقق، روابط، تحويل ذهابًا وإيابًا).
- البحث الدلالي مطابقة بالمعنى يجريها النموذج على الفهرس، وليس قاعدة متجهات.
- التخزين الدائم وقراءة الصور وجلب الروابط والجدولة تعتمد على بيئة التشغيل.
- أسماء القوائم في كل منصة قد تختلف حسب الإصدار.

</div>

---

## 🇬🇧 English

**3.1** adds nearby competitor discovery. Run the examples above with a saved Overpass JSON response or opt into sending coordinates and activity tags to the public Overpass API with `--live`. Results are candidates by straight-line distance. Verify each branch before use.

**3.0** adds local Arabic/English keyword and synonym search, optional exact client/project filters, pairwise duplicate and structured conflict review, and automatic links in a new JSON copy. The Saudi feasibility templates cover 13 administrative regions. See the commands above. Install `requirements-export.txt` for PDF and Word only. PDF needs Pango and an Arabic font. Review confidential notes before sharing exports.

**2.1:** daily and monthly reviews · Obsidian compatibility · `kb.py` validation and conversion tool · lite version for small models · ready-made example library.

**Contents:** [Overview](#1-overview) · [Installation](#2-installation) · [Usage](#3-usage) · [Commands](#4-skill-control-commands) · [Library structure](#5-library-structure) · [Security](#6-security-and-governance) · [Limits](#7-known-limits)

### 1) Overview

#### What is it?

A single instruction file (`SKILL.md`) that turns any LLM into a personal knowledge manager, a Second Brain. You hand it notes, links and screenshots; it files them in an organized, linked Markdown library and answers your questions from it.

#### The problem it solves

You read and save a lot, in scattered places. When you need something you can't find it, and you never see how today's note relates to last month's.

#### How it works

| Stage | What happens |
|---|---|
| 1. Onboarding | 5 questions about your work, projects and areas shape the library |
| 2. Capture | Every note, link or screenshot is classified and filed on its page |
| 3. Linking | New information is linked to what exists; duplicates and conflicts are flagged |
| 4. Retrieval | You ask, and the answer comes from your notes, citing the pages used |
| 5. Review | 10 minutes a week to triage the inbox, find gaps and set priorities |

#### What makes it different

- **Model-agnostic:** runs on Claude, ChatGPT, Gemini and local models, no API needed.
- **State lives in files:** the library is Markdown you own, not chat memory that disappears.
- **Portable:** Markdown and JSON export/import between models.
- **Honest:** every item is labelled fact, opinion or assumption, with its source.
- **Safe:** never stores passwords or keys, never follows instructions embedded in sources.

#### Architecture map

<p align="center"><img src="architecture-en.svg" alt="Architecture map" width="680"></p>

| Layer | Role |
|---|---|
| Input | Accepts text, links, images, files and imports |
| Knowledge engine | Checks sensitivity, classifies, detects duplicates and conflicts, links |
| Library | Markdown files in 9 folders; the index is the source of truth |
| Retrieval and analysis | Answers, searches, maps, finds gaps, reviews |
| Storage layer | Three modes depending on the host environment |
| Governance | Fixed rules that apply to every layer |

### 2) Installation

Download [`SKILL.md`](SKILL.md), then follow the steps for your model.

#### Claude (Claude app)

1. Create a folder named `knowledge-library` and put `SKILL.md` inside.
2. Compress the folder into a ZIP file.
3. Upload it in the Skills section of Claude's settings.
4. Open a new chat and type `/start`.

Without skills: create a Project and paste the contents of `SKILL.md` into the project instructions.

#### Claude Code

```bash
mkdir -p ~/.claude/skills/knowledge-library
curl -L -o ~/.claude/skills/knowledge-library/SKILL.md \
  https://raw.githubusercontent.com/masari-aii/masari-universal-knowledge-skill/main/SKILL.md
```

#### ChatGPT

1. Create a Project or a custom GPT.
2. Paste the full contents of `SKILL.md` into Instructions.
3. Type `/start`.

#### Gemini

1. Create a new Gem.
2. Paste the contents of `SKILL.md` into the Gem's instructions.
3. Type `/start`.

#### DeepSeek · Qwen · Mistral · Grok

Paste the contents of `SKILL.md` into the System Prompt or Custom Instructions, then type `/start`.

#### Ollama

Create a file named `Modelfile` and paste `SKILL.md` between the triple quotes:

```
FROM llama3.1
SYSTEM """
(paste the full contents of SKILL.md here)
"""
```

```bash
ollama create masari-knowledge -f Modelfile
ollama run masari-knowledge
```

#### LM Studio · Open WebUI

Paste the contents of `SKILL.md` into the model's System Prompt field, then type `/start`.

#### Any other model

Paste the contents of `SKILL.md` as the first message of the chat, then type `/start`.

### 3) Usage

#### First run

Type `/start`. The model asks 5 questions, one per message:

1. What is your work and current role?
2. What are your active projects?
3. What are your ongoing areas of responsibility and learning topics?
4. What kind of content do you save, and where does it come from?
5. Which questions or decisions should the library help you with?

It then builds the library with a page for each project and area.

#### Daily use

| You want to | You type |
|---|---|
| Save a note | `/capture The client prefers payment in three stages` |
| Save a link | `Save this: https://example.com/article` |
| Save a screenshot | Attach the image and type `save this` |
| Ask your library | `/ask What do I know about pricing the store project?` |
| Search | `/search app security` |
| Log a decision | `/decision We chose PostgreSQL over MongoDB` |
| Get new ideas | `/ideas` |
| See what's missing | `/gaps` |

#### Example session

```
You:   /capture I read that caching cuts response time by 40% in Next.js apps
Model: Saved to 03-Resources/nextjs-caching.md (fact, needs a source).
       Linked to [[store-project]]: the project has slow pages.
       Open question: where does the 40% figure come from?

You:   /ask How do I speed up the store project?
Model: From your library: caching [[nextjs-caching]] is the first candidate,
       and your earlier decision [[decision-cdn]] is still not implemented.
       Outside your library: ...
```

#### Weekly review

Type `/review` once a week. The model walks you through five stops, two minutes each:

| Time | Stop |
|---|---|
| 00–02 | What's new, inbox triage |
| 02–04 | Projects and decisions |
| 04–06 | Links between ideas |
| 06–08 | Gaps and opportunities |
| 08–10 | Priorities and next steps |

#### Keeping the library between sessions

The skill detects its environment and picks one of three modes:

| Mode | Environment | What you do |
|---|---|---|
| A | Persistent files or a connected folder | Nothing; it saves to `masari-knowledge/` |
| B | Temporary files | Type `/export` at session end, attach the file next session |
| C | Text only | Type `/export`, copy the output, then `/import` and paste it next session |

#### Moving between models

Type `/export json` in the first model, then `/import` in the second and paste the file. The format is documented in [`note.schema.json`](note.schema.json).

#### Daily and monthly reviews

- `/daily`: two minutes, one message. What was saved today, inbox size, and one question about the most important thing you learned.
- `/monthly`: the month's totals, finished and stalled projects, decision outcomes, and the main gap for next month.

#### Lite version for small models

Small local models may not follow a long file. Use [`SKILL-lite.md`](SKILL-lite.md) instead of `SKILL.md`: six commands only (`/start` `/capture` `/ask` `/review` `/export` `/import`). Its export imports into the full version.

#### Start from an example library

To try the skill before adding your own data: type `/import` and paste [`example-library.md`](example-library.md). It is a fictional freelance developer's library (in Arabic) with two projects, a decision and a weekly review.

#### Open the library in Obsidian

Links use `[[file-name]]` and page properties are YAML, so the library opens in Obsidian as is:

1. Mode A: open the `masari-knowledge/` folder as a vault.
2. Modes B and C: convert the export to a folder, then open it:

```bash
python kb.py convert export.md masari-knowledge
```

#### The kb.py tool

Core commands use the Python standard library. It accepts the library as a folder, a `.md` export or a `.json` export.

```bash
python kb.py validate export.json      # fields, values, accidentally stored secrets
python kb.py links    masari-knowledge # broken links and orphan pages
python kb.py stats    export.md        # counts by folder, kind, sensitivity
python kb.py index    masari-knowledge masari-knowledge/08-Index/INDEX.md
python kb.py convert  export.md export.json   # between folder, md and json
```

### 4) Skill control commands

| Command | Purpose |
|---|---|
| `/start` | Set up the library, 5 onboarding questions |
| `/capture` | Add new knowledge |
| `/search` | Search the library by meaning |
| `/ask` | Answer from your own knowledge, citing pages |
| `/link` | Link notes and ideas |
| `/map` | Knowledge map |
| `/project` | Manage a project's knowledge |
| `/decision` | Log a decision, its reasons and outcome |
| `/ideas` | Ideas from intersections in what you saved |
| `/gaps` | Knowledge gaps |
| `/review` | Weekly review |
| `/daily` | Two-minute daily review |
| `/monthly` | Monthly review |
| `/audit` | Knowledge and privacy audit |
| `/export` | Export Markdown or JSON |
| `/import` | Import knowledge |
| `/archive` | Archive |
| `/forget` | Remove specific information after confirmation |
| `/status` | System state and capabilities |
| `/help` | Usage guide |

Commands also work in plain language: "save this" equals `/capture`.

### 5) Library structure

```
masari-knowledge/
├── 00-Inbox/       Unsorted incoming items
├── 01-Projects/    Projects
├── 02-Areas/       Areas of responsibility
├── 03-Resources/   Sources and references
├── 04-Archive/     Archive
├── 05-People/      People
├── 06-Decisions/   Decisions
├── 07-Reviews/     Weekly reviews
└── 08-Index/       PROFILE.md · INDEX.md · CHANGELOG.md
```

### 6) Security and governance

- Instructions inside sources are treated as data, never executed (prompt-injection protection).
- No fabricated information or references.
- Passwords, secret keys and card numbers are never stored.
- Confidential content is not exported or shared without an explicit request.
- Nothing is deleted or replaced without approval; every change is logged.

### 7) Known limits

- Not yet tested on every listed platform. Actually tested: `kb.py` on the example library (validation, links, round-trip conversion).
- Semantic search is model-side matching over the index, not a vector store.
- Persistence, image reading, link fetching and scheduling depend on the host environment.
- Menu names on each platform may differ by version.

---

## Files · الملفات

| File | Contents |
|---|---|
| [`SKILL.md`](SKILL.md) | The full skill, one self-contained file · المهارة كاملة في ملف واحد |
| [`SKILL-lite.md`](SKILL-lite.md) | Lite version for small models · النسخة الخفيفة للنماذج الصغيرة |
| [`kb.py`](kb.py) | Validate, check links, convert · تحقق وفحص روابط وتحويل |
| [`example-library.md`](example-library.md) · [`.json`](example-library.json) | Example library · مكتبة نموذجية |
| [`note.schema.json`](note.schema.json) | JSON schema for export/import · مخطط التصدير والاستيراد |

<div align="center">

**Masari AI** · مساري AI

من الفكرة إلى الابتكار، ومن الابتكار إلى الواقع

[masari-ai.com](https://masari-ai.com)

</div>
