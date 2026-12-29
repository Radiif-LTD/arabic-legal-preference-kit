# Arabic Legal Preference Kit

A small, dependency-free kit for lawyers who compare two AI answers to the same Arabic legal question and pick the better one: a JSON schema for one comparison record, a ranking rubric, three illustrative records, and a script that validates records, measures agreement between two lawyers, scores gold questions, and exports the results as **DPO** pairs (`prompt`, `chosen`, `rejected`) and **SFT** examples from lawyers' rewrites.

[العربية](README.ar.md)

> **Important:** the three example records are illustrative only. Their answer texts are placeholders written by AI to show the format. They were **not reviewed by a lawyer**, state no legal rule, and are **not legal advice**. They contain no real people's data.

## What's inside

| Path | What it is |
|---|---|
| `schema/preference_record.schema.json` | JSON Schema (2020-12) for one A/B comparison by one lawyer |
| `RUBRIC.md` | The 5 ranking criteria, in the order that decides the choice |
| `examples/sample.jsonl` | 3 illustrative records: a clear winner, both answers wrong with a rewrite, and a gold trap item |
| `tools/preference_kit.py` | `validate`, `agreement`, `gold`, `export-dpo`, `export-sft` (standard library only) |
| `tests/` | Unit tests |

## Example record (shortened)

```json
{"id": "demo-001", "jurisdiction": "SA", "regulation": "labor",
 "question": "كم المدة المتاحة لي للاعتراض على حكم ابتدائي في قضية عمالية؟",
 "criteria": {"outcome": "B", "citation": "B", "jurisdiction_deadlines": "B", "limits": "B", "clarity": "A"},
 "choice": "B", "reason": "Answer A cited a regulation that does not apply to labor cases.",
 "error_tags": ["article_from_other_law", "wrong_deadline"], "review_status": "illustrative_not_reviewed"}
```

Answer A was clearer, but it lost on the first criterion (outcome), so B wins. `validate` would reject `"choice": "A"` here.

## Use it

```bash
python tools/preference_kit.py validate examples/sample.jsonl
python tools/preference_kit.py agreement lawyer_a.jsonl lawyer_b.jsonl
python tools/preference_kit.py gold reviews.jsonl
python tools/preference_kit.py export-dpo reviews.jsonl > dpo.jsonl
python tools/preference_kit.py export-sft reviews.jsonl > sft.jsonl
python -m unittest discover -s tests
```

## Why this kit

A general annotator tends to prefer the longer, more fluent answer. In law, a fluent answer with a wrong article, a court without jurisdiction or another country's law can do more harm than a short correct one. This kit puts the lawyer's order of judgment into the data format itself. Read more:

- [Arabic legal RLHF data: how lawyers rank model answers](https://radiif.com/en/blog/arabic-legal-rlhf-data)
- [How to test a Saudi legal AI model](https://radiif.com/en/blog/test-saudi-legal-ai-model)
- [Saudi legal AI training data](https://radiif.com/en/blog/saudi-legal-ai-training-data)
- [Arabic LLM evaluation service](https://radiif.com/services/arabic-llm-evaluation?lang=en)
- [Arabic data review service](https://radiif.com/services/arabic-data-review?lang=en)
- [Radiif as a boutique Arabic data partner](https://radiif.com/arabic-data-partner?lang=en)

## More from Radiif

- Organization: [github.com/Radiif-LTD](https://github.com/Radiif-LTD)
- [saudi-legal-ai-eval](https://github.com/Radiif-LTD/saudi-legal-ai-eval): toolkit for testing Saudi legal AI answers, including the citation-trap test
- [arabic-medical-ai-review-kit](https://github.com/Radiif-LTD/arabic-medical-ai-review-kit): review records and agreement for Arabic medical AI answers
- [saudi-legal-citation-trap](https://huggingface.co/datasets/RADIIF-LTD/saudi-legal-citation-trap) on Hugging Face
- Pilot requests: [radiif.com/contact](https://radiif.com/contact?lang=en)

## License

Apache-2.0
