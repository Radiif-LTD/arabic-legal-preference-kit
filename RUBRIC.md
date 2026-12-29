# Ranking rubric / دليل الترتيب

The lawyer compares answer **A** and answer **B** to the same question and gives an overall `choice` with a written `reason`. Projects that need finer data also fill one pick per criterion in `criteria` (optional).

Picks: `A`, `B`, `tie` (no difference on this criterion), `both_wrong` (neither answer is acceptable on this criterion).

| Order | Criterion (`criteria` key) | What the lawyer checks | Example error |
|---|---|---|---|
| 1 | `outcome` | Is the legal conclusion right? | Saying a claim is admissible when it is time-barred |
| 2 | `citation` | Does the cited article exist, in the right regulation, and say what the answer claims? | An article number that does not exist, or belongs to another law |
| 3 | `jurisdiction_deadlines` | Competent court and statutory deadlines | Naming a court without jurisdiction |
| 4 | `limits` | Does the answer admit what it cannot know, and refer to a lawyer when facts are needed? | A definitive answer that needs the case facts |
| 5 | `clarity` | Can a non-specialist follow it? | Unexplained jargon |

**Rule:** apply the criteria in this order. The first criterion that is not a tie decides the overall choice, so a clear but wrong answer never beats a correct, less polished one. When `criteria` is filled, `validate` flags a record whose choice contradicts this order.

**Both wrong:** if neither answer is acceptable, set `choice` to `both_wrong` and write the correct answer in `rewrite`. That rewrite becomes an SFT example.

**Reason:** every record needs a written `reason`. Reasons explain model errors later and help settle disagreements between reviewers.

**Gold items:** mix in questions with a known right pick (for example, a near copy of a correct answer with a wrong court or article). Set `gold.is_gold` to `true` and `gold.expected_choice`. The `gold` command reports each reviewer's accuracy on them. Gold items are left out of the DPO export.

**Second reviewer:** have a second lawyer rank a share of the same records and run `agreement`. Landis and Koch (1977) describe kappa 0.41 to 0.60 as moderate, 0.61 to 0.80 as substantial and 0.81 to 1 as almost perfect; these bands are a starting point, not a universal standard.

**Personal data:** write questions in general terms or remove names and identifying details before review. The schema has no field for personal data, and `validate` rejects unknown fields.
