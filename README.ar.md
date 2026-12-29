<div dir="rtl" lang="ar">

# حقيبة تفضيل الإجابات القانونية العربية

حقيبة صغيرة بلا اعتماديات للمحامين الذين يقارنون إجابتين من الذكاء الاصطناعي عن نفس السؤال القانوني العربي ويختارون الأفضل. تضم مخطط JSON لسجل مقارنة واحد، ودليل ترتيب، و**28 سجلًا حقيقيًا راجعها محامون يعملون مع رديف**، وأداة تتحقق من السجلات، وتقيس الاتفاق بين محاميَين، وتحسب نتيجة الأسئلة الذهبية، وتصدّر النتائج كأزواج **DPO** (السؤال، والإجابة المفضلة، والإجابة المرفوضة) وأمثلة **SFT** من الإجابات التي أعاد المحامي كتابتها.

[English](README.md)

> **عن السجلات:** السجلات الـ28 في `examples/lawyer_reviewed.jsonl` مراجعات حقيقية من عمل رديف في مراجعة الأسئلة القانونية السعودية (ديسمبر 2026). الأسئلة ولّدها نموذج ذكاء اصطناعي من أحكام قضائية سعودية منشورة، والإجابة (A) هي إجابة النموذج. أما الإجابة (B) والسبب فكتبهما محامٍ يظهر برمز فقط (R1 أو R2 أو R3). راجع كل سجل محامٍ واحد ولم يخضع لمراجعة ثانية. السجلات الستة المعلّمة `gold` أسئلة ذهبية: الإجابة (A) فيها خاطئة عمدًا، وكشفها المحامي في كل مرة. وفي السجلات الـ22 الأخرى صحح المحامي إجابة النموذج. السجلات عينة لتوضيح الشكل والطريقة، **وليست استشارة قانونية**، ولا تحتوي على بيانات شخصية للمراجعين أو أطراف القضايا.

## ماذا يوجد في الحقيبة

| المسار | ما هو |
|---|---|
| `schema/preference_record.schema.json` | مخطط JSON لمقارنة واحدة بين إجابتين (A وB) يجريها محامٍ واحد |
| `RUBRIC.md` | معايير الترتيب الخمسة بالترتيب الذي يحسم الاختيار |
| `examples/lawyer_reviewed.jsonl` | 28 سجلًا راجعها محامون: 22 صحح فيها المحامي إجابة النموذج، و6 أسئلة ذهبية |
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

السؤال: «متى ترفض المحكمة الدعوى لعدم كفاية البينة؟». إجابة النموذج (A) جعلت رفض المدعي توجيه اليمين شرطًا لرفض الدعوى. المحامي (R3) اختار إجابته المعدلة (B)، وكتب السبب: «طلب توجيه اليمين الحاسمة حق للمدعي، وليس شرطا لرفض الدعوى»، مع السند من نظام الإثبات.

اختيارات المعايير الخمسة لكل سجل (`criteria`) اختيارية: استخدمها في مشاريعك حتى يتحقق أمر `validate` من أن كل اختيار يتبع ترتيب المعايير.

## الاستخدام

<div dir="ltr">

```bash
python tools/preference_kit.py validate examples/lawyer_reviewed.jsonl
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
