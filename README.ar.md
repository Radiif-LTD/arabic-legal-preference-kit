<div dir="rtl" lang="ar">

# حقيبة تفضيل الإجابات القانونية العربية

حقيبة صغيرة بلا اعتماديات للمحامين الذين يقارنون إجابتين من الذكاء الاصطناعي عن نفس السؤال القانوني العربي ويختارون الأفضل. تضم مخطط JSON لسجل مقارنة واحد، ودليل ترتيب، وثلاثة سجلات توضيحية، وأداة تتحقق من السجلات، وتقيس الاتفاق بين محاميَين، وتحسب نتيجة الأسئلة الذهبية، وتصدّر النتائج كأزواج **DPO** (السؤال، والإجابة المفضلة، والإجابة المرفوضة) وأمثلة **SFT** من الإجابات التي أعاد المحامي كتابتها.

[English](README.md)

> **تنبيه مهم:** السجلات الثلاثة توضيحية فقط. نصوص الإجابات فيها نصوص بديلة كتبها الذكاء الاصطناعي لتوضيح الشكل، **ولم يراجعها محامٍ**، ولا تقرر أي حكم نظامي، **وليست استشارة قانونية**. ولا تحتوي على بيانات أشخاص حقيقيين.

## ماذا يوجد في الحقيبة

| المسار | ما هو |
|---|---|
| `schema/preference_record.schema.json` | مخطط JSON لمقارنة واحدة بين إجابتين (A وB) يجريها محامٍ واحد |
| `RUBRIC.md` | معايير الترتيب الخمسة بالترتيب الذي يحسم الاختيار |
| `examples/sample.jsonl` | 3 سجلات توضيحية: فائز واضح، وإجابتان خاطئتان مع إعادة كتابة، وسؤال ذهبي فيه إجابة فخ |
| `tools/preference_kit.py` | أوامر `validate` و`agreement` و`gold` و`export-dpo` و`export-sft` بمكتبة بايثون القياسية فقط |
| `tests/` | اختبارات |

## المعايير بالترتيب

1. **صحة الحكم:** هل النتيجة القانونية صحيحة؟
2. **صحة الإحالة:** هل المادة موجودة وفي النظام الصحيح وتقول ما تدعيه الإجابة؟
3. **الاختصاص والمهل:** المحكمة المختصة والمواعيد النظامية.
4. **الحدود:** هل اعترفت الإجابة بما لا تعرفه، وأحالت لمحامٍ حين تلزم وقائع القضية؟
5. **الوضوح:** هل يفهمها غير المختص؟

أول معيار لا تتساوى فيه الإجابتان يحسم الاختيار، فلا تتفوق إجابة واضحة وخاطئة على إجابة صحيحة أقل تنسيقًا. ويرفض أمر `validate` السجل الذي يخالف هذا الترتيب.

## مثال (مختصر)

السؤال: «كم المدة المتاحة لي للاعتراض على حكم ابتدائي في قضية عمالية؟». الإجابة (A) أوضح، لكنها أحالت إلى نظام لا ينطبق، فخسرت في المعيار الأول، واختار المحامي (B) وكتب السبب.

## الاستخدام

<div dir="ltr">

```bash
python tools/preference_kit.py validate examples/sample.jsonl
python tools/preference_kit.py agreement lawyer_a.jsonl lawyer_b.jsonl
python tools/preference_kit.py gold reviews.jsonl
python tools/preference_kit.py export-dpo reviews.jsonl > dpo.jsonl
python tools/preference_kit.py export-sft reviews.jsonl > sft.jsonl
```

</div>

## اقرأ أكثر

- [بيانات RLHF القانونية العربية: كيف يرتّب المحامون إجابات النماذج](https://radiif.com/blog/arabic-legal-rlhf-data)
- [كيف تختبر نموذج ذكاء اصطناعي قانوني سعودي](https://radiif.com/blog/test-saudi-legal-ai-model)
- [بيانات تدريب الذكاء الاصطناعي القانوني السعودي](https://radiif.com/blog/saudi-legal-ai-training-data)
- [خدمة تقييم النماذج اللغوية العربية](https://radiif.com/services/arabic-llm-evaluation)
- [خدمة تدقيق البيانات العربية](https://radiif.com/services/arabic-data-review)
- [رديف شريك بيانات عربية متخصص](https://radiif.com/arabic-data-partner)

## المزيد من رديف

- الحساب على GitHub: [github.com/Radiif-LTD](https://github.com/Radiif-LTD)
- [saudi-legal-ai-eval](https://github.com/Radiif-LTD/saudi-legal-ai-eval): أدوات لاختبار إجابات الذكاء الاصطناعي القانوني السعودي
- [arabic-medical-ai-review-kit](https://github.com/Radiif-LTD/arabic-medical-ai-review-kit): حقيبة مراجعة إجابات الذكاء الاصطناعي الطبي بالعربية
- [saudi-legal-citation-trap](https://huggingface.co/datasets/RADIIF-LTD/saudi-legal-citation-trap) على Hugging Face
- لطلب تجربة: [radiif.com/contact](https://radiif.com/contact)

## الرخصة

Apache-2.0

</div>
