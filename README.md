Last updated: 2026-12-08

# مكتبة openhal للغة APL

مكتبة hal للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hal`.

## التثبيت

```
عمار مكتبة تحميل openhal
```

أو من داخل مشروعك:

```apl
استورد hal
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hal`، فلازم تكون متسطبة:

```
pip install openhal
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 21، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هال_إعداد_إعداد` | `hal.config.Config` | دالة |
| `هال_إعداد_حمّل_إعداد` | `hal.config.load_config` | دالة |
| `هال_باكس_باك` | `hal.packs.Pack` | دالة |
| `هال_باكس_حمّل_باكس` | `hal.packs.load_packs` | دالة |
| `هال_باكس_رول` | `hal.packs.Rule` | دالة |
| `هال_هوك_اسك_اوتبوت` | `hal.hook.ask_output` | دالة |
| `هال_هوك_اقرأ_ينبوت` | `hal.hook.read_input` | دالة |
| `هال_هوك_الو_اوتبوت` | `hal.hook.allow_output` | دالة |
| `هال_هوك_ديتيكت_بروتوكول` | `hal.hook.detect_protocol` | دالة |
| `هال_هوك_ديني_اوتبوت` | `hal.hook.deny_output` | دالة |
| `هال_هوك_يكستراكت_كوماند` | `hal.hook.extract_command` | دالة |
| `هال_يفالوات_بارس_أعلام` | `hal.evaluate.parse_flags` | دالة |
| `هال_يفالوات_جلب_مسار_ارجس` | `hal.evaluate.get_path_args` | دالة |
| `هال_يفالوات_ديسيسيون` | `hal.evaluate.Decision` | دالة |
| `هال_يفالوات_سانيتيز` | `hal.evaluate.sanitize` | دالة |
| `هال_يفالوات_طابق_رول` | `hal.evaluate.match_rule` | دالة |
| `هال_يفالوات_قسّم_سيجمينتس` | `hal.evaluate.split_segments` | دالة |
| `هال_يفالوات_نورماليز` | `hal.evaluate.normalize` | دالة |
| `هال_يفالوات_يفالوات` | `hal.evaluate.evaluate` | دالة |
| `هال_يفالوات_يكستراكت_هيريدوك` | `hal.evaluate.extract_heredoc` | دالة |
| `هال_يفالوات_يكستراكت_ينلين` | `hal.evaluate.extract_inline` | دالة |
| `هال_هوك_كلاود` | `hal.hook.CLAUDE` | ثابت |
| `هال_هوك_كوبيلوت` | `hal.hook.COPILOT` | ثابت |
